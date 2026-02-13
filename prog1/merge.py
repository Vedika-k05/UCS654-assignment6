import sys
import os
from pydub import AudioSegment

output_f=sys.argv[1]

merged=AudioSegment.empty()

for file in os.listdir("trimmed"):
    audio=AudioSegment.from_file(os.path.join("trimmed", file))
    merged+=audio

merged.export(output_f, format="mp3")

print("Created Successfully")
