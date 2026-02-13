import os
from moviepy.editor import VideoFileClip

os.makedirs("audios",exist_ok=True)

for file in os.listdir("videos"):
    if file.endswith((".mp4",".mkv",".webm")):
        vd=os.path.join("videos",file)
        audio_p=os.path.join("audios",file.rsplit(".",1)[0]+".mp3")

        clip=VideoFileClip(vd)
        clip.audio.write_audiofile(audio_p)
        clip.close()

print("completed")