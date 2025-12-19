# 🔧 FFmpeg Installation Required

## Issue
The command-line voice system (`main.py`) requires **FFmpeg** to be installed for Whisper to process audio files.

**Error you're seeing:**
```
FileNotFoundError: [WinError 2] The system cannot find the file specified
```

## Solution: Install FFmpeg

### Option 1: Using Chocolatey (Recommended)
```powershell
# Install Chocolatey first (if not installed)
Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

# Install FFmpeg
choco install ffmpeg
```

### Option 2: Manual Installation
1. Download FFmpeg from: https://www.gyan.dev/ffmpeg/builds/
2. Extract the zip file
3. Add the `bin` folder to your Windows PATH
4. Restart your terminal

### Option 3: Use the Web Interface Instead! ✅

**The web interface works WITHOUT FFmpeg!**

Just open: **http://localhost:5000**

- ✅ No FFmpeg needed
- ✅ Browser handles all audio
- ✅ Speaks responses directly
- ✅ Works right now!

## Quick Test

After installing FFmpeg, restart `main.py`:
```bash
python main.py
```

Or just use the web interface at http://localhost:5000 - it's already working!
