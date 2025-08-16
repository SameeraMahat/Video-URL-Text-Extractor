import os
import re
import yt_dlp
import whisper

# Sanitize filename (for backup safety)
def sanitize_filename(name):
    return re.sub(r'[\\/*?:"<>|\']', "", name).strip().replace("  ", " ")

# STEP 1: Download audio from YouTube and save as mp3 with video ID
def download_audio_from_youtube(url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'quiet': True,
        'outtmpl': '%(id)s.%(ext)s',  # Use video ID instead of title
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    print(" Downloading audio from YouTube...")
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        video_id = info['id']
        file_name = f"{video_id}.mp3"
        return file_name

# STEP 2: Transcribe using Whisper
def transcribe_audio(file_path):
    print(" Transcribing using Whisper...")
    model = whisper.load_model("base")  # You can use "tiny", "base", "small", "medium", or "large"
    result = model.transcribe(file_path)
    return result['text']

# STEP 3: Save transcription to file
def save_transcription(text, filename="transcription.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"✅ Transcription saved to: {filename}")

# MAIN: Input + process
if __name__ == "__main__":
    yt_url = input("📺 Enter YouTube URL: ").strip()
    audio_file = download_audio_from_youtube(yt_url)
    transcription = transcribe_audio(audio_file)
    print("\n🗣️ Transcription Output:\n", transcription)
    save_transcription(transcription)
