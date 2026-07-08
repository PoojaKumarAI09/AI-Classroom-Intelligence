import os
import whisper

# Get project root folder
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Input audio path
audio_path = os.path.join(
    project_root,
    "datasets",
    "audio",
    "lecture01.wav"
)

# Output transcript path
transcript_path = os.path.join(
    project_root,
    "datasets",
    "transcripts",
    "lecture01_transcript.txt"
)

print("Loading Whisper model...")
model = whisper.load_model("base")

print("Transcribing audio...")
result = model.transcribe(audio_path)

transcript = result["text"]

with open(transcript_path, "w", encoding="utf-8") as file:
    file.write(transcript)

print("\n✅ Transcript generated successfully!")
print(f"Transcript saved at: {transcript_path}")