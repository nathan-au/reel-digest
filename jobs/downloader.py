import asyncio
from yt_dlp import YoutubeDL
from core.constants import YDL_OPTS_AUDIO_DOWNLOAD, YDL_OPTS_VIDEO_DOWNLOAD

async def download_audio(reel_url):
    def sync_download_audio():
        try:
            with YoutubeDL(YDL_OPTS_AUDIO_DOWNLOAD) as ydl:
                ydl.download([reel_url])
                return True
        except Exception:
            return False

    return await asyncio.to_thread(sync_download_audio)
    
async def download_video(reel_url):

    def sync_download_video():
        try:
            with YoutubeDL(YDL_OPTS_VIDEO_DOWNLOAD) as ydl:
                ydl.download([reel_url])
            return True
        except Exception:
            return False
    
    return await asyncio.to_thread(sync_download_video)