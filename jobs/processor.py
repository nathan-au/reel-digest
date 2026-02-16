import asyncio
from jobs.extractor import recognize_speech, capture_screenshot, recognize_text
from jobs.downloader import download_audio, download_video
from jobs.summarizer import generate_summary
from jobs.investigator import get_reel_id, get_reel_duration, get_reel_description
from data.insert import insert_reel
from data.select import select_saved_summary

async def process_reel(reel_url):
    reel_id = await get_reel_id(reel_url)
    if (reel_id != None):
        saved_reel_summary = await select_saved_summary(reel_id)
        if (saved_reel_summary != None):
            print("(" + reel_id + ") [cached] Process complete.")
            return saved_reel_summary

    print("(" + reel_id + ") [1/4] Downloading reel...")
    audio_download_status, video_download_status = await asyncio.gather(
        download_audio(reel_url),
        download_video(reel_url)
    )

    if (audio_download_status == False or video_download_status == False):
        return None
    
    print("(" + reel_id + ") [2/4] Extracting content...")
    reel_transcript, reel_description, screenshot_capture_status = await asyncio.gather(
        recognize_speech(),
        get_reel_description(reel_url),
        capture_screenshot()
    )

    if (reel_transcript == None):
        reel_transcript = ""
    if (reel_description == None):
        reel_description = ""
    if (screenshot_capture_status):
        screenshot_text = await recognize_text()
        if (screenshot_text == None):
            screenshot_text = ""

    if (reel_transcript == "" and reel_description == "" and screenshot_text == ""):
        return None
    
    print("(" + reel_id + ") [3/4] Generating summary...")
    reel_summary = await generate_summary(reel_transcript, reel_description, screenshot_text)
    if (reel_summary == None):
        return None
    
    print("(" + reel_id + ") [4/4] Process complete.")

    if (reel_id != None):
        reel_duration = await get_reel_duration(reel_url)
        if (reel_duration == None):
            reel_duration = 0
        await insert_reel(reel_id, reel_url, reel_summary, reel_duration)
    else:
        print("Reel could not be saved.")
    
    return reel_summary