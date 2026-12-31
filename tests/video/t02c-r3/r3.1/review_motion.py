"""Read a local R3.1 MP4. Python 3.9+ and FFmpeg. Coordinates are specific to this shot."""
import json
import subprocess
import argparse
import hashlib
from pathlib import Path
from statistics import median

def measure(filename):
    # Read only the red plane around the lit edge, before the final push-in.
    # Use a short vertical average to reduce codec noise. Do not scale pixels.
    left, width, top, height = 108, 204, 1076, 100
    first, last = 135, 188
    crop = f"crop={width}:{height}:{left}:{top}"
    filt = f"trim=start_frame={first}:end_frame={last+1},{crop},format=rgb24,extractplanes=r"
    data = subprocess.check_output([
        "ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(filename),
        "-an", "-vf", filt, "-fps_mode", "passthrough", "-f", "rawvideo", "-"
    ])
    size = height * width
    if len(data) != (last-first+1)*size:
        raise ValueError("Missing frames in the review interval")
    tracks = {}
    for y in (1080, 1120, 1170):
        x = {}
        for f in range(first, last+1):
            start = (f-first)*size + (y-top-3)*width
            values = [sum(data[start+j:start+j+width*7:width]) for j in range(width)]
            x[f] = left + values.index(max(values))
        # Median over three neighbouring frames, replicated boundary values.
        smooth = {f: median((x.get(f-1, x[f]), x[f], x.get(f+1, x[f]))) for f in x}
        out = min(range(first, 143), key=smooth.get)
        rebound = max(range(149, 170), key=smooth.get)
        settle = min(range(rebound, 181), key=smooth.get)
        mid = (smooth[out] + smooth[rebound])/2
        half = next(f for f in range(out, rebound+1) if smooth[f] >= mid)
        tracks[str(y)] = {
            "outermost_fx": [out, smooth[out]],
            "half_return_f": half,
            "innermost_fx": [rebound, smooth[rebound]],
            "next_outward_fx": [settle, smooth[settle]],
            "return_px": smooth[rebound]-smooth[out],
            "rebound_px": smooth[rebound]-smooth[settle],
            "max_step_px": max(abs(smooth[f]-smooth[f-1]) for f in range(first+1, last+1)),
        }
    return {"red_rim_by_y": tracks}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("movie", type=Path)
    parser.add_argument("--match", action="store_true", help="Require the exact reviewed MP4 and motion trace")
    args = parser.parse_args()
    path = args.movie.resolve(strict=True)
    if args.match:
        record = Path(__file__).with_name("measurements.json")
        export = json.loads(record.read_text(encoding="utf-8"))
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1048576), b""):
                digest.update(chunk)
        if digest.hexdigest() != export["sha256"]:
            raise SystemExit("FAIL Export differs from the reviewed file")
    result = measure(path)
    if args.match:
        trace = Path(__file__).with_name("motion.json")
        if result != json.loads(trace.read_text(encoding="utf-8")):
            raise SystemExit("FAIL Edge trace differs from the recorded decode")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
