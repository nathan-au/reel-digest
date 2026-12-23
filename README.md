# reel-digest: Short videos as text summaries

A Telegram bot that turns Instagram Reels, YouTube Shorts and TikTok videos into written summaries. Share a link and get back a title, key takeaways, referenced resources and next steps.

## How it works

1. **Download** the audio and video with [yt-dlp](https://github.com/yt-dlp/yt-dlp).
2. **Extract** a speech transcript (Google Web Speech API), the post description, and on-screen text (Tesseract OCR on a frame taken at 1 second).
3. **Summarize** with the `granite4` model running locally in [Ollama](https://ollama.com).
4. **Store** the summary in SQLite, so a video that was already processed is answered from the cache.

## Requirements

- Python 3.13+
- FFmpeg
- Tesseract
- Ollama with the `granite4` model
- A Telegram bot token from [@BotFather](https://t.me/BotFather)

On macOS:

```bash
brew install ffmpeg tesseract ollama
ollama pull granite4
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create `core/config.py` (gitignored):

```python
REEL_DIGEST_BOT_TOKEN = "your-telegram-bot-token"
```

## Usage

With Ollama running:

```bash
python -m app.main
```

Then send your bot a video link.

| Command | Description |
|---------|-------------|
| `/start` | Welcome message |
| `/help` | List of commands |
| `/recent` | Your 5 most recent summaries |

To inspect the database:

```bash
python -m data.utils
```

## Project structure

```
app/    Telegram bot and entry point
core/   Constants and local config
data/   SQLite connection, tables and queries
jobs/   Download, extraction and summarization pipeline
```

## Limitations

- Downloads go to fixed file names, so videos sent at the same time can overwrite each other.
- Query strings are removed from links, so `youtube.com/watch?v=` links do not work. `youtu.be` links are not accepted.
- Audio is sent to Google for transcription. Summarization runs locally.
