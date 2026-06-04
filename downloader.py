import os
import sys
import json
import shutil
import subprocess
import yt_dlp

URL = sys.argv[1]

DOWNLOAD_DIR = "downloads"
OUTPUT_DIR = "output"

os.makedirs(DOWNLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ----------------------------
# Check FFmpeg
# ----------------------------

if shutil.which("ffmpeg") is None:
    raise Exception("FFmpeg not found in PATH")

print("Downloading audio...")

# ----------------------------
# Download Audio
# ----------------------------

ydl_opts = {
    "format": "bestaudio/best",
    "outtmpl": os.path.join(DOWNLOAD_DIR, "song.%(ext)s"),
    "noplaylist": True
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl: #type:ignore
    ydl.download([URL])

# ----------------------------
# Locate Downloaded File
# ----------------------------

audio_file = None

for file in os.listdir(DOWNLOAD_DIR):
    if file.startswith("song."):
        audio_file = os.path.join(DOWNLOAD_DIR, file)
        break

if not audio_file:
    raise Exception("Audio download failed")

print("Downloaded:", audio_file)

# ----------------------------
# Convert To MP3
# ----------------------------

mp3_file = os.path.abspath(
    os.path.join(DOWNLOAD_DIR, "song.mp3")
)

print("Converting to MP3...")

subprocess.run([
    "ffmpeg",
    "-y",
    "-i",
    audio_file,
    mp3_file
], check=True)

print("MP3:", mp3_file)

# ----------------------------
# Audio Separation
# ----------------------------

print("Separating audio...")

audio_separator_exe = os.path.join(
    "venv",
    "Scripts",
    "audio-separator.exe"
)

if not os.path.exists(audio_separator_exe):
    raise Exception(
        f"audio-separator not found: {audio_separator_exe}"
    )

subprocess.run([
    audio_separator_exe,
    mp3_file,
    "--output_dir",
    OUTPUT_DIR
], check=True)

print("Separation complete")

# ----------------------------
# Scan Output Files
# ----------------------------

results = {}

for root, dirs, files in os.walk(OUTPUT_DIR):
    for file in files:

        lower = file.lower()
        path = os.path.abspath(
            os.path.join(root, file)
        )

        if "vocal" in lower:
            results["vocals"] = path

        elif "drum" in lower:
            results["drums"] = path

        elif "bass" in lower:
            results["bass"] = path

        elif "other" in lower:
            results["other"] = path

        elif "instrument" in lower:
            results["instrumental"] = path

# ----------------------------
# Create Karaoke Track
# ----------------------------

if (
    "drums" in results and
    "bass" in results and
    "other" in results
):

    karaoke_file = os.path.abspath(
        os.path.join(
            OUTPUT_DIR,
            "karaoke.wav"
        )
    )

    print("Creating karaoke track...")

    subprocess.run([
        "ffmpeg",
        "-y",
        "-i", results["drums"],
        "-i", results["bass"],
        "-i", results["other"],
        "-filter_complex",
        "amix=inputs=3:duration=longest",
        karaoke_file
    ], check=True)

    results["karaoke"] = karaoke_file

print("\n====================")
print("OUTPUT FILES")
print("====================")
print(json.dumps(results, indent=4))