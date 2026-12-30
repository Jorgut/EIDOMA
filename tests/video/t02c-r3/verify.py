"""Check a local T02C review export. Requires Python 3.9+, ffmpeg and ffprobe."""
import argparse
import array
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys


def run(*args):
    return subprocess.check_output(args)


def probe(path, *flags):
    return json.loads(run("ffprobe", "-v", "error", "-of", "json", *flags, path))


def require(ok, label):
    if not ok:
        raise SystemExit("FAIL " + label)


def digest(path):
    sha = hashlib.sha256()
    with path.open("rb") as data:
        for chunk in iter(lambda: data.read(1048576), b""):
            sha.update(chunk)
    return sha.hexdigest()


def decode(path, *flags):
    return run("ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", path, *flags, "-")


def rgb(path):
    raw = decode(path, "-map", "0:v:0", "-frames:v", "1", "-pix_fmt", "rgb24",
                 "-f", "rawvideo")
    require(len(raw) == 1080 * 1920 * 3, "RGB frame size")
    return raw


def measure(movie, plate):
    streams = probe(movie, "-show_streams")["streams"]
    require(sorted(s["codec_type"] for s in streams) == ["audio", "video"], "streams")
    a, v = sorted(streams, key=lambda s: s["codec_type"])
    require((v["width"], v["height"], v["sample_aspect_ratio"]) == (1080, 1920, "1:1"),
            "raster / sample aspect")
    require((v["codec_name"], v["pix_fmt"]) == ("h264", "yuv420p"), "video codec")
    require(Fraction(v["avg_frame_rate"]) == Fraction(v["r_frame_rate"]) == 30, "fps")
    require((a["codec_name"], int(a["sample_rate"]), a["channels"]) == ("aac", 48000, 2),
            "audio codec / rate / channels")
    for track in (v, a):
        require(int(track["start_pts"]) == 0, track["codec_type"] + " start")
        require(int(track["duration_ts"]) * Fraction(track["time_base"]) == Fraction(47, 5),
                track["codec_type"] + " duration")
    frames = probe(movie, "-select_streams", "v:0", "-show_frames",
                   "-show_entries", "frame=pts")["frames"]
    require(len(frames) == 282, "decoded frame count")
    tb = Fraction(v["time_base"])
    require(all(row["pts"] * tb == Fraction(i, 30) for i, row in enumerate(frames)),
            "nonuniform display timestamp")
    checks = decode(movie, "-map", "0:v:0", "-fps_mode", "passthrough",
                    "-f", "framehash", "-hash", "sha256").decode().splitlines()
    hashes = [line.split(",")[-1].strip() for line in checks if line and line[0] != "#"]
    require(len(hashes) == len(set(hashes)) == 282, "repeated or missing decoded frames")
    audio = array.array("h")
    audio.frombytes(decode(movie, "-map", "0:a:0", "-f", "s16le", "-acodec", "pcm_s16le"))
    if sys.byteorder != "little":
        audio.byteswap()
    # Exclude extra AAC padding beyond the track's presentation time.
    audio = audio[:451200 * 2]
    require(len(audio) == 902400, "short audio")
    peak_index = max(range(len(audio)), key=lambda n: abs(audio[n]))
    peak = abs(audio[peak_index])
    require(0 < peak < 32767, "silent audio or full-scale sample")
    result = {
        "sha256": digest(movie),
        "video": {"codec": v["codec_name"], "size": [v["width"], v["height"]],
                  "rate_fps": 30, "start_pts": v["start_pts"], "duration_ms": 9400,
                  "decoded_frames": len(frames), "unique_frames": len(set(hashes)),
                  "uniform_pts": True, "pixel_format": v["pix_fmt"]},
        "audio": {"codec": a["codec_name"], "sample_rate_hz": int(a["sample_rate"]),
                  "channels": a["channels"], "start_pts": a["start_pts"], "duration_ms": 9400,
                  "peak_time_s": round((peak_index // 2) / 48000, 5),
                  "peak_dbfs": round(20 * math.log10(peak / 32768), 2)}
    }
    if plate:
        ref = probe(plate, "-select_streams", "v:0", "-show_streams")["streams"][0]
        require((ref["width"], ref["height"]) == (1080, 1920), "reference plate size")
        first, expected = rgb(movie), rgb(plate)
        mse = sum((x - y) ** 2 for x, y in zip(first, expected)) / len(first)
        result["f000_rgb_psnr_db"] = round(10 * math.log10(255**2 / mse), 2) if mse else "lossless"
        require(mse <= 255**2 / 10**3.8, "opening frame below 38 dB")
        # Coordinates use the decoded 1080 x 1920 raster, origin at the top left.
        boxes = {"head": (515, 59, 805, 339), "dress": (554, 603, 696, 1022),
                 "shoes": (479, 1632, 844, 1866)}
        result["f000_rgb_mae_8bit"] = {}
        for label, (x0, y0, x1, y1) in boxes.items():
            diff = 0
            for y in range(y0, y1):
                i, j = 3 * (1080 * y + x0), 3 * (1080 * y + x1)
                diff += sum(abs(x - y) for x, y in zip(first[i:j], expected[i:j]))
            result["f000_rgb_mae_8bit"][label] = round(diff / (3*(x1-x0)*(y1-y0)), 3)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("movie", type=Path)
    parser.add_argument("--plate", type=Path, help="Optional 1080 x 1920 reference PNG")
    parser.add_argument("--match", action="store_true", help="Require the reviewed export's SHA-256")
    args = parser.parse_args()
    result = measure(args.movie.resolve(strict=True),
                     args.plate.resolve(strict=True) if args.plate else None)
    if args.match:
        prior = json.loads(Path(__file__).with_name("measurements.json").read_text(encoding="utf-8"))
        require(result["sha256"] == prior["sha256"], "file differs from the reviewed export")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
