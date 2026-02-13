from flask import Flask, request, render_template_string
import os, re, zipfile
import smtplib
from email.message import EmailMessage
import threading

app=Flask(__name__)

def is_valid_email(email):
    pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email)

def zip_file(fname):
    zip_name="mashup.zip"
    with zipfile.ZipFile(zip_name,'w') as z:
        z.write(fname)
    return zip_name

def send_email(receiver, file_path):
    sender="vedika.kapur@gmail.com"
    password="aenzikewswohmopo"

    msg=EmailMessage()
    msg["Subject"]="Your Mashup File"
    msg["From"]=sender
    msg["To"]=receiver
    msg.set_content("Mashup attached")

    with open(file_path,"rb") as f:
        msg.add_attachment(
            f.read(),
            maintype="application",
            subtype="zip",
            filename="mashup.zip"
        )

    with smtplib.SMTP_SSL("smtp.gmail.com",465) as server:
        server.login(sender,password)
        server.send_message(msg)

def generate_and_send(singer,videos,duration,email):
    try:
        cmd=f'python 102313060.py"{singer}" {videos} {duration} mashup.mp3'
        result=os.system(cmd)
        if result!= 0:
            print("Error generating mashup")
            return
        
        zipname=zip_file("mashup.mp3")
        send_email(email, zipname)
        print(f"Mashup sent to {email}")

    except Exception as e:
        print("Error:", e)

# HTML template
HTML = """
<h2>Mashup Web Service</h2>
<form method="post">
Singer Name:<br>
<input name="singer" required><br><br>

Number of Videos (>10):<br>
<input name="videos" type="number" required><br><br>

Duration in seconds (>20):<br>
<input name="duration" type="number" required><br><br>

Email ID:<br>
<input name="email" required><br><br>

<input type="submit">
</form>

<p style="color:red;">{{error}}</p>
<p style="color:green;">{{success}}</p>
"""

@app.route("/", methods=["GET","POST"])
def home():
    error=""
    success=""

    if request.method =="POST":
        singer=request.form['singer']
        videos=request.form['videos']
        duration=request.form['duration']
        email=request.form['email']

        if not is_valid_email(email):
            error="Invalid email"
            return render_template_string(HTML, error=error)

        if int(videos)<=10:
            error="Videos must be greater than 10"
            return render_template_string(HTML, error=error)

        if int(duration)<=20:
            error="Duration to be greater than 20 seconds"
            return render_template_string(HTML, error=error)
        try:
            videos=int(videos)
            duration=int(duration)
        except:
            error="Videos and Duration -numeric"
            return render_template_string(HTML, error=error)
        
        threading.Thread(target=generate_and_send, args=(singer, videos, duration, email)).start()
        success="Mashup generation started"

    return render_template_string(HTML,error=error,success=success)

if __name__ == "__main__":
    app.run(debug=True,use_reloader=False)
