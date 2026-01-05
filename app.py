import os
import subprocess
import base64
import requests
from flask import Flask, render_template, jsonify, Response, url_for
import cv2
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
os.makedirs("static", exist_ok=True)

capture_confirmed = False

# Function to run SightSpeak script and capture logs
def run_sightspeak():
    """Run sightspeak.py and capture its logs in real-time."""
    env = dict(os.environ, PYTHONUNBUFFERED="1")  

    process = subprocess.Popen(
        ["python", "sightspeak.py"],  
        stdout=subprocess.PIPE,  
        stderr=subprocess.PIPE,  
        text=True,  
        env=env  
    )

    for line in iter(process.stdout.readline, ''):  
        if line:
            yield f"data: {line.strip()}\n\n"  
            process.stdout.flush()  

    for line in iter(process.stderr.readline, ''):  
        if line:
            yield f"data: {line.strip()}\n\n"  
            process.stderr.flush()

    process.stdout.close()
    process.stderr.close()
    process.wait()

@app.route("/")
def home():
    """Render the home page."""
    return render_template("index.html")

@app.route("/start-system", methods=["POST"])
def start_system():
    """Start the SightSpeak system (login/register)."""
    global capture_confirmed
    capture_confirmed = False  
    return jsonify({
        "status": "Success",
        "message": "System started. Please follow the prompts for login or registration.",
    })

@app.route("/stream")
def stream():
    """Streams real-time logs of the SightSpeak system."""
    return Response(run_sightspeak(), mimetype="text/event-stream")

if __name__ == "__main__":
    app.run(debug=True)
