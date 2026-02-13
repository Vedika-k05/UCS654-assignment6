import sys
import os

if len(sys.argv) != 5:
    print(" python <RollNumber.py> <SingerName> <NumberOfVideos> <AudioDuration> <OutputFileName>")
    sys.exit(1)

singer=sys.argv[1]
no_videos=int(sys.argv[2])
duration=int(sys.argv[3])
output=sys.argv[4]

if no_videos<=10:
    print("NumberOfVideos must be > 10")
    sys.exit(1)

if duration<=20:
    print("Duration must be > 20")
    sys.exit(1)

if os.system(f'python download.py "{singer}" {no_videos}') != 0:
    sys.exit("Download failed")

if os.system("python convert.py") != 0:
    sys.exit("Conversion failed")

if os.system(f"python trim.py {duration}") != 0:
    sys.exit("Trimming failed")

if os.system(f"python merge.py {output}") != 0:
    sys.exit("Merging failed")

print("Pipeline Completed Successfully!")
