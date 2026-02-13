import sys
import os
import yt_dlp 
singer=sys.argv[1]
no_video=int(sys.argv[2])

os.makedirs("videos",exist_ok=True)
search_query = f"ytsearch{no_video}:{singer}"
opts={
    'format':'best',
    'outtmpl':'videos/%(title)s.%(ext)s',
}
with yt_dlp.YoutubeDL(opts) as yt:
     yt.download([search_query])
     
print("Download Completed")

