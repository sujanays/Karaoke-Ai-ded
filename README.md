# Karaoke-Ai-ded
🎵 Cross-platform audio downloader and AI stem separator built with Node.js, Python, yt-dlp, FFmpeg, and Audio Separator. Download audio from thousands of websites and extract vocals, drums, bass, other instruments, and instrumentals.


A cross-platform application that downloads audio from websites supported by **yt-dlp**, converts media using **FFmpeg**, and separates audio into individual stems using **Audio Separator**.

Built with:

* 🟢 Node.js (CLI Frontend)
* 🐍 Python (Backend Processing)
* 🎬 FFmpeg (Media Conversion)
* 🎵 yt-dlp (Media Downloading)
* 🤖 Audio Separator (AI Stem Separation)

---

## ✨ Features

* 🌎 Download audio from thousands of supported websites
* 🎵 Extract high-quality audio automatically
* 🔄 Convert audio to MP3 using FFmpeg
* 🤖 AI-powered source separation
* 🎤 Extract Vocals
* 🎼 Extract Instrumental Tracks
* 💻 Cross-platform support

  * Windows
  * macOS
  * Linux

---

# 📁 Project Structure

```text
.
├── app.js
├── downloader.py
├── package.json
├── README.md
├── downloads/
├── output/
├── node_modules/
└── venv/
```

---

# 🌍 Supported Platforms

| Platform | Supported |
| -------- | --------- |
| Windows  | ✅         |
| macOS    | ✅         |
| Linux    | ✅         |

---

# 📋 Prerequisites

Before installing, ensure the following software is available on your system:

| Software     | Required |
| ------------ | -------- |
| Node.js 18+  | ✅        |
| Python 3.11+ | ✅        |
| FFmpeg       | ✅        |

---

# 🟢 Install Node.js

Download and install Node.js:

https://nodejs.org

Verify installation:

```bash
node -v
npm -v
```

---

# 🐍 Install Python

Download Python:

https://www.python.org/downloads/

Verify installation:

```bash
python --version
```

Recommended:

```text
Python 3.11.x
```

---

# 🎬 Install FFmpeg

## Windows

Using Winget:

```cmd
winget install Gyan.FFmpeg
```

Verify:

```cmd
ffmpeg -version
```

---

## macOS

Using Homebrew:

```bash
brew install ffmpeg
```

Verify:

```bash
ffmpeg -version
```

---

## Ubuntu / Debian

```bash
sudo apt update
sudo apt install ffmpeg
```

Verify:

```bash
ffmpeg -version
```

---

## Fedora

```bash
sudo dnf install ffmpeg
```

---

## Arch Linux

```bash
sudo pacman -S ffmpeg
```

---

# 🚀 Installation

## 1. Clone Repository

```bash
git clone https://github.com/sujanays/Karaoke-Ai-ded.git

cd Karaoke-Ai-ded
```

---

## 2. Install Node.js Dependencies

Initialize project:

```bash
npm init -y
```

Install dependencies:

```bash
npm install dotenv
```

---

## 3. Create Python Virtual Environment

### Windows

```cmd
py -3.11 -m venv venv

venv\Scripts\activate
```

---

### macOS / Linux

```bash
python3.11 -m venv venv

source venv/bin/activate
```

---

## 4. Upgrade Pip

```bash
python -m pip install --upgrade pip
```

---

## 5. Install Python Dependencies

```bash
pip install yt-dlp
pip install audio-separator
pip install onnxruntime
```

---

# ✅ Verify Installation

## yt-dlp

```bash
yt-dlp --version
```

---

## FFmpeg

```bash
ffmpeg -version
```

---

## Audio Separator

### Windows

```cmd
venv\Scripts\audio-separator.exe --list_models
```

### macOS / Linux

```bash
venv/bin/audio-separator --list_models
```

A successful installation will display the available AI separation models.

---

# ▶️ Running The Application

Activate the Python virtual environment first.

### Windows

```cmd
venv\Scripts\activate
```

### macOS / Linux

```bash
source venv/bin/activate
```

Start the application:

```bash
node app.js
```

You will be prompted for a URL:

```text
Enter video/audio URL: _________________________
```

---

# 📂 Output Files

Downloaded audio:

```text
downloads/
└── song.mp3
└── song.webm
```
Song.webm is created by yt-dlp module which is then converted to song.mp3 by ffmpeg module.

Separated stems:




Depending on the selected AI model, filenames may vary slightly:


```text
output/
song_(Vocals).flac
song_(Instrumental).flac
```
These are the most witnessed output files.
Output files might include other files such as drums.flac, bass.flac, etc based on the model you select for stem separation.
---

# 🌎 Supported Websites

This project uses **yt-dlp**, which supports thousands of websites.

Examples include:

* ▶️ YouTube
* 🎵 SoundCloud
* 📸 Instagram
* 🎬 Vimeo
* 📘 Facebook
* 🎮 Twitch
* 🎵 TikTok
* 🐦 X (Twitter)
* 👽 Reddit
* 🎧 Mixcloud
* And many more

View all supported extractors:

```bash
yt-dlp --list-extractors
```

---

# 🔧 Troubleshooting

## FFmpeg Not Found

Error:

```text
FFmpeg not found in PATH
```

Verify installation:

```bash
ffmpeg -version
```

If FFmpeg is not recognized, ensure it has been added to your system PATH.

---

## Missing ONNX Runtime

Install manually:

```bash
pip install onnxruntime
```

For NVIDIA GPU acceleration:

```bash
pip install onnxruntime-gpu
```

---

## Python Version Issues

Verify:

```bash
python --version
```

Recommended:

```text
Python 3.11.x
```

---

# 🔄 Updating Dependencies

Update yt-dlp:

```bash
pip install -U yt-dlp
```

Update Audio Separator:

```bash
pip install -U audio-separator
```

Update ONNX Runtime:

```bash
pip install -U onnxruntime
```

---

# 🛠️ Technology Stack

| Technology      | Purpose            |
| --------------- | ------------------ |
| Node.js         | CLI Frontend       |
| Python          | Backend Processing |
| yt-dlp          | Media Downloading  |
| FFmpeg          | Media Conversion   |
| Audio Separator | AI Stem Separation |
| ONNX Runtime    | Model Inference    |

---

# 📄 .gitignore

Create a `.gitignore` file:

```gitignore
# Python
venv/
__pycache__/
*.pyc

# Node.js
node_modules/

# Generated Files
downloads/
output/

# Audio Files
*.mp3
*.wav
*.flac
*.webm

# OS Files
.DS_Store
Thumbs.db
```

---

> **📝 Note**
>
> After the initial setup is complete and the required AI model has been downloaded, stem extraction works entirely **offline**.
>
> Internet access is only required for:
>
> * Downloading media via `yt-dlp`
> * Downloading AI separation models during their first use
>
> Once `song.mp3` has been downloaded and the model is available locally, the application can generate:
>
> * 🎤 Vocals
> * 🎼 Instrumental
>
> completely on your local machine without an internet connection.
>
> **⏱️ Processing Time**
>
> Audio separation is performed locally using AI models. Processing time may vary depending on:
>
> * 💻 CPU performance
> * 🎮 GPU availability and acceleration
> * 🧠 Available RAM
> * 💾 Storage speed
> * 🎵 Audio duration
> * 🤖 Selected AI model
>
> More powerful hardware will generally produce results faster, while longer audio files and larger models may require additional processing time.

# 🙏 Acknowledgements

This project would not be possible without the incredible work of the open-source community.

Special thanks to the creators and maintainers of:

- 🎵 yt-dlp — Media downloading and extraction
- 🤖 Audio Separator — AI-powered audio stem separation
- 🎬 FFmpeg — Media processing and conversion
- 🧠 ONNX Runtime — High-performance AI model inference
- 🐍 Python — Backend processing
- 🟢 Node.js — Application runtime

Their work makes projects like this possible.

Please consider supporting these projects and their contributors.
---


