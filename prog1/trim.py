import sys
import os
from pydub import AudioSegment
AudioSegment.converter = "ffmpeg"
AudioSegment.ffprobe = "ffprobe"

duration=int(sys.argv[1])
os.makedirs("trimmed",exist_ok=True)

for file in os.listdir("audios"):
    audio=AudioSegment.from_file(os.path.join("audios", file))
    trimmed=audio[:duration * 1000]#secs
    trimmed.export(os.path.join("trimmed", file), format="mp3")

print("Trimming Completed")
