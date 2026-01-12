#!/usr/bin/env python3
import subprocess
import signal
import time
from pathlib import Path

OUT_DIR = Path.home() / "videos"
CAM_INDEX = 0  # change if needed (0 is typical)

def start_h264_recording(out_path: Path) -> subprocess.Popen:
    cmd = [
        "rpicam-vid",
        "-n",                 # no preview
        "--camera", str(CAM_INDEX),
        "-t", "0",            # run until stopped
        "--codec", "h264",    # raw H.264 stream
        "--signal",           # allow SIGUSR2 clean stop
        "-o", str(out_path),
        # Optional tuning (uncomment if you want):
        # "--width", "1920", "--height", "1080",
        # "--framerate", "30",
        # "--bitrate", "12000000",
    ]
    print("Starting:", " ".join(cmd))
    return subprocess.Popen(cmd)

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
