from moviepy import VideoFileClip
import os

# Get project root folder
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Input video path
video_path = os.path.join(
    project_root,
    "datasets",
    "raw_videos",
    "lecture01.mp4"
)

# Output audio path
audio_path = os.path.join(
    project_root,
    "datasets",
    "audio",
    "lecture01.wav"
)

print("Loading video...")

video = VideoFileClip(video_path)

print("Extracting audio...")

video.audio.write_audiofile(
    audio_path,
    codec="pcm_s16le"
)

video.close()

print("\n✅ Audio extracted successfully!")
print(audio_path)