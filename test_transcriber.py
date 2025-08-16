import whisper
model = whisper.load_model("base")
result = model.transcribe("your_audio_or_video.mp4")
print(result["text"])
