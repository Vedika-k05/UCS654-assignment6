# Mashup Generator System

## 1. Objective

The objective of this assignment is to:

-   Download N videos of a given singer from YouTube (N \> 10)\
-   Convert downloaded videos into audio files\
-   Cut first Y seconds of each audio (Y \> 20 seconds)\
-   Merge all clipped audios into a single mashup file\
-   Provide both CLI and Web interfaces\
-   Send the final mashup file via email in ZIP format (Web Version)

------------------------------------------------------------------------

## 2. Program 1 -- Command Line Mashup Generator
### 2.1 Usage

``` bash
python <RollNumber>.py "<SingerName>" <NumberOfVideos> <AudioDuration> <OutputFileName>
```

**Example:**

``` bash
python 102313060.py "Arijit Singh" 15 30 output.mp3
```

### 2.2 Input Validation

The program performs the following checks:

-   Correct number of parameters\
-   NumberOfVideos must be greater than 10\
-   AudioDuration must be greater than 20\
-   Proper exception handling for invalid inputs

### 2.3 Methodology

**Step 1: Video Download** - Library Used: `yt-dlp` - Downloads N videos
using YouTube search query - Stores videos in `videos/` folder

**Step 2: Audio Extraction** - Library Used: `moviepy` - Extracts audio
from downloaded video files

**Step 3: Audio Trimming** - Library Used: `pydub` - Cuts first Y
seconds from each audio file

**Step 4: Audio Merging** - Merges all trimmed audio clips - Exports
final mashup as MP3

------------------------------------------------------------------------

## 3. Program 2 -- Web-Based Mashup Service

### 3.1 Description

The web application allows users to:

-   Enter singer name\
-   Enter number of videos (\>10)\
-   Enter duration (\>20 seconds)\
-   Enter valid email address

The mashup is generated in background and sent to the provided email in
ZIP format.

### 3.2 Methodology

**Step 1: User Interface** - Built using Flask - HTML form collects user
input

**Step 2: Validation** - Email validation using regular expressions -
Numeric validation for video count and duration - Constraint checking as
per assignment

**Step 3: Background Processing** - Uses threading - Prevents server
blocking during mashup generation

**Step 4: File Compression** - Final MP3 is compressed using `zipfile`

**Step 5: Email Delivery** - Uses SMTP over SSL - Sends ZIP file as
email attachment

------------------------------------------------------------------------

## 4. Results

### 4.1 Sample Execution (Program 1)

  Singer Name    Videos   Duration (sec)   Output File   Status
  -------------- -------- ---------------- ------------- ---------
  Arijit Singh   15       30               output.mp3    Success
  Sharry Maan    20       25               mashup.mp3    Success

### 4.2 Web Application Output

-   User submits form\
-   Mashup is generated\
-   ZIP file created\
-   Email received successfully with attachment

------------------------------------------------------------------------







