#!/usr/bin/env python3
import subprocess
import signal
import time
from pathlib import Path

OUT_DIR = Path.home() / "pi3_vids"
#meow
CAM_INDEX = 0  # change if needed (0 is typical)

def start_h264_recording(out_path: Path) -> subprocess.Popen:
    cmd = [
        "rpicam-vid",
        "--width", "1920",
        "--height", "1080",
        "-t", "5000",          # 5000 ms = 5 seconds
        "--codec", "h264",     # ensure .h264 output
        "-o", str(out_path),
        "-f",                  # force overwrite if file exists
    ]
    print("Running:", " ".join(cmd))
    return subprocess.Popen(cmd)  # or subprocess.run(cmd, check=True) if you want to block


def stop_recording(proc: subprocess.Popen):
    if proc and proc.poll() is None:
        print("Stopping (SIGUSR2)...")
        proc.send_signal(signal.SIGUSR2)
        proc.wait()
        print("Stopped.")

def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    ts = time.strftime("%Y%m%d_%H%M%S")
    out_path = OUT_DIR / f"pi4_hawkeye_{ts}.h264"

    input("Press ENTER to START recording...")
    proc = start_h264_recording(out_path)

    input("Press ENTER to STOP recording...")
    stop_recording(proc)

    print(f"Saved: {out_path}")

if __name__ == "__main__":
    main()
