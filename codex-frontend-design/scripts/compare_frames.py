"""Compare selected decoded frames of two already aligned local videos."""
import argparse
import json
import os
import re
import subprocess
import tempfile
from fractions import Fraction
from pathlib import Path


def run(args):
    result = subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True,
                            encoding="utf-8", errors="replace")
    if result.returncode:
        raise ValueError(f"{args[0]}: {result.stderr.strip()[-1500:]}")
    return result


def frame_list(arg):
    try:
        values = [int(v.strip()) for v in arg.split(",")]
    except ValueError:
        raise argparse.ArgumentTypeError("Use comma-separated integer frame numbers.") from None
    if not values or min(values) < 0:
        raise argparse.ArgumentTypeError("Frame numbers start at zero.")
    return sorted(set(values))


def probe(path):
    if not path.is_file():
        raise ValueError(f"Input file not found: {path}")
    fields = "stream=width,height,sample_aspect_ratio,avg_frame_rate,r_frame_rate:stream_side_data=rotation"
    streams = json.loads(run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                              "-show_entries", fields, "-of", "json", path]).stdout)["streams"]
    if not streams:
        raise ValueError(f"No video stream: {path.name}")
    stream = streams[0]
    if any(float(s.get("rotation", 0)) % 360 for s in stream.get("side_data_list", [])):
        raise ValueError(f"Normalize the display rotation before comparing: {path.name}")
    sar = stream.get("sample_aspect_ratio")
    pixel = Fraction(1) if sar in (None, "N/A", "0:1") else Fraction(sar.replace(":", "/"))
    aspect = pixel * Fraction(stream["width"], stream["height"])
    rate = stream["avg_frame_rate"]
    if rate in ("0/0", "N/A"):
        rate = stream["r_frame_rate"]
    if rate in ("0/0", "N/A") or Fraction(rate) <= 0 or aspect <= 0:
        raise ValueError(f"Unknown frame rate or aspect ratio: {path.name}")
    return stream, Fraction(rate), aspect


def sample(path, folder, ids, width, height):
    folder.mkdir()
    select = "+".join(f"eq(n,{n})" for n in ids)
    filters = f"select='{select}',showinfo=checksum=0,scale={width}:{height}:flags=lanczos,setsar=1"
    log = run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "info", "-nostats", "-copyts",
               "-i", path, "-map", "0:v:0", "-an", "-vf", filters, "-fps_mode", "passthrough",
               "-frames:v", str(len(ids)), "-start_number", "0", "-pix_fmt", "rgb24",
               "-threads", "1", folder / "%08d.ppm"]).stderr
    time_bases = set(re.findall(r"config in time_base:\s*(\d+/\d+)", log))
    records = re.findall(r"\bn:\s*(\d+)\s+pts:\s*(-?\d+)\s+pts_time:", log)
    if len(time_bases) != 1 or len(records) != len(ids):
        raise ValueError(f"{path.name}: could not decode every requested frame with a stable timestamp "
                         f"base ({len(records)}/{len(ids)} decoded). Check frame numbers.")
    tick = Fraction(time_bases.pop())
    samples = {}
    for n, (i, pts) in zip(ids, records):
        image = folder / f"{int(i):08d}.ppm"
        if not image.is_file():
            raise ValueError(f"Missing decoded frame {n} for {path.name}")
        samples[n] = (int(pts), image)
    return tick, samples


def publish(panel, out):
    """Make the completed directory visible without replacing another run's result."""
    if os.name == "nt":
        panel.rename(out)  # Windows rename refuses an existing destination.
        return
    # POSIX rename can replace an existing empty directory. Reserve a new one
    # and expose the index only after all of its images are present.
    out.mkdir()
    added = []
    try:
        for item in sorted(panel.iterdir(), key=lambda p: p.name == "index.json"):
            dst = out / item.name
            os.link(item, dst)
            added.append((item, dst))
    except BaseException:
        for item, dst in added:
            if dst.exists() and os.path.samestat(item.stat(), dst.lstat()):
                dst.unlink()
        try:
            out.rmdir()
        except OSError:
            pass  # Leave unrelated files alone.
        raise


def compare(args):
    out = args.out_dir.absolute()
    if out.exists() or out.is_symlink():
        raise ValueError(f"Choose a new output directory: {out}")
    paths = [args.reference.resolve(), args.output.resolve()]
    meta = [probe(path) for path in paths]
    _, rate, aspect = meta[0]
    if rate != meta[1][1]:
        raise ValueError(f"Frame rates differ ({rate}, {meta[1][1]}). Align the two timelines first.")
    if aspect != meta[1][2]:
        raise ValueError(f"Display aspect ratios differ ({aspect}, {meta[1][2]}). Align the crops first.")
    width = args.width
    if width < 1:
        raise ValueError("Width must be positive.")
    height = max(1, round(width / aspect))
    ids = sorted(set([0, *args.frames]))
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".frame-pairs-", dir=out.parent) as work:
        tmp = Path(work)
        decoded = [sample(path, tmp / str(i), ids, width, height) for i, path in enumerate(paths)]
        ticks = [data[0] for data in decoded]
        # One coarse clock tick can account for quantization; never accept a half-frame phase slip.
        tolerance = min(sum(ticks), Fraction(1, 4) / rate)
        panel = tmp / "panels"
        panel.mkdir()
        report = {
            "layout": ["reference", "output", "absolute RGB difference x6 (clipped at 255)"],
            "frame_rate": str(rate), "display_aspect_ratio": str(aspect),
            "panel_px": [width, height], "pts_tolerance_s": float(tolerance), "videos": [], "frames": []
        }
        for path, (stream, _, _), (tick, samples) in zip(paths, meta, decoded):
            report["videos"].append({"name": path.name, "encoded_px": [stream["width"], stream["height"]],
                                     "time_base": str(tick), "first_pts": samples[0][0]})
        stack = ("[0:v]format=gbrp,split[l][a];[1:v]format=gbrp,split[m][b];"
                 "[a][b]blend=all_mode=difference,lutrgb=r=val*6:g=val*6:b=val*6[d];"
                 "[l][m][d]hstack=inputs=3,format=rgb24")
        for n in args.frames:
            pts = [samples[n][0] for _, samples in decoded]
            times = [(samples[n][0] - samples[0][0]) * tick for tick, samples in decoded]
            if abs(times[0] - times[1]) > tolerance:
                raise ValueError(f"Frame {n}: timestamps differ after subtracting each video's first PTS "
                                 f"({float(times[0]):.6f}s, {float(times[1]):.6f}s). Align events first.")
            name = f"frame-{n:06d}.png"
            run(["ffmpeg", "-v", "error", "-i", decoded[0][1][n][1], "-i", decoded[1][1][n][1],
                 "-filter_complex", stack, "-frames:v", "1", "-threads", "1", panel / name])
            report["frames"].append({"frame": n, "pts": pts, "relative_seconds": [float(t) for t in times],
                                     "image": name})
        (panel / "index.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                                         encoding="utf-8")
        publish(panel, out)
    print(f"Compared {len(args.frames)} frame(s): {out / 'index.json'}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--frames", type=frame_list, required=True, help="0-based frames, e.g. 210,2610,3549")
    parser.add_argument("--out-dir", type=Path, required=True, help="New directory for panels and index.json")
    parser.add_argument("--width", type=int, default=640, help="Width of each comparison panel (default 640)")
    args = parser.parse_args()
    try:
        compare(args)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Comparison failed: {exc}\n")


if __name__ == "__main__":
    main()

