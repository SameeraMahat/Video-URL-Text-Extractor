import whisper
import os

def transcribe(video_path):
    print("📥 Loading Whisper model...")
    model = whisper.load_model("base") 

    print(f"🎬 Transcribing: {video_path}")
    result = model.transcribe(video_path)
    
    text = result["text"]
    print(" Transcription Done!")

    # Save output to a .txt file
    base = os.path.splitext(os.path.basename(video_path))[0]
    output_file = f"{base}_transcription.txt"
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(text)
    
    print(f" Transcript saved to: {output_file}")

if __name__ == "__main__":
    video_file = "news.mp4"  
    transcribe(video_file)
