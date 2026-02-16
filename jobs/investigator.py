import asyncio
from yt_dlp import YoutubeDL
from core.constants import YDL_OPTS_INFO
async def get_reel_id(reel_url):
    def sync_get_reel_id():
        try:
            with YoutubeDL(YDL_OPTS_INFO) as ydl:
                reel_id = ydl.extract_info(reel_url, download = False).get("id")
            return reel_id
        except Exception:
            return None
        
    return await asyncio.to_thread(sync_get_reel_id)
    
async def get_reel_duration(reel_url):
    def sync_get_reel_duration():
        try:
            with YoutubeDL(YDL_OPTS_INFO) as ydl:
                reel_duration = ydl.extract_info(reel_url, download = False).get("duration")
            return reel_duration
        except Exception:
            return None
    
    return await asyncio.to_thread(sync_get_reel_duration)

async def get_reel_description(reel_url):
    def sync_get_reel_description():
        try:
            with YoutubeDL(YDL_OPTS_INFO) as ydl:
                reel_description = ydl.extract_info(reel_url, download = False).get("description")
            return reel_description
        except Exception:
            return None
    
    return await asyncio.to_thread(sync_get_reel_description)