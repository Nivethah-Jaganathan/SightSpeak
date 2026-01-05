import cv2
import time
import os
import json
import base64
import requests
import speech_recognition as sr
from gtts import gTTS
import pygame
from dotenv import load_dotenv

pygame.mixer.init()
load_dotenv()

# Function to speak text
def speak(text):
    tts = gTTS(text=text, lang='en')
    audio_file = f"temp_audio_{int(time.time())}.mp3"
    tts.save(audio_file)
    
    pygame.mixer.music.load(audio_file)
    pygame.mixer.music.play()
    
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

# Function to recognize speech
def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text
        except sr.UnknownValueError:
            print("Sorry, I could not understand the audio.")
        except sr.RequestError:
            print("Could not request results from Google Speech Recognition service.")
    return None

# Function to capture image
def capture_image():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise Exception("Could not open the camera.")
    
    print("Camera opened successfully. Capturing image in 3 seconds...")
    time.sleep(3)
    
    ret, frame = cap.read()
    if not ret:
        raise Exception("Failed to capture frame.")
    
    image_path = "captured_image.jpg"
    cv2.imwrite(image_path, frame)
    cap.release()  # Release the camera
    
    # Open the image using the system's default viewer (Windows)
    os.system("start captured_image.jpg")  # Windows

    print(f"Image saved as {image_path}") 
    return image_path

# Function to register a user
def register_user():
    speak("Please say your name.")
    print("Please say your name.")
    while True:
        name = recognize_speech()
        if name:
            break
        speak("I didn't catch that. Please say your name again.")
        print("I didn't catch that. Please say your name again.")
    
    speak("Please say your password.")
    print("Please say your password.")
    while True:
        password = recognize_speech()
        if password:
            break
        speak("I didn't catch that. Please say your password again.")
        print("I didn't catch that. Please say your password again.")
    
    user_data = {"name": name, "password": password}
    with open("user_data.json", "w") as f:
        json.dump(user_data, f)
    
    speak("Registration successful!")
    print("Registration successful!")
    ask_to_capture(name)

# Function to login a user
def login_user():
    if not os.path.exists("user_data.json"):
        speak("No user registered. Please register first.")
        print("No user registered. Please register first.")
        return
    
    with open("user_data.json", "r") as f:
        user_data = json.load(f)
    
    speak("Please say your password.")
    print("Please say your password.")
    while True:
        password = recognize_speech()
        if password == user_data["password"]:
            speak(f"Welcome back, {user_data['name']}!")
            print(f"Welcome back, {user_data['name']}!")
            ask_to_capture(user_data['name'])
            break
        speak("Incorrect password. Please try again.")
        print("Incorrect password. Please try again.")

# Function to ask if the user wants to capture
def ask_to_capture(name):
    speak("Do you want to capture? Please say your password to confirm.")
    print("Do you want to capture? Please say your password to confirm.")
    while True:
        password = recognize_speech()
        if password:
            with open("user_data.json", "r") as f:
                user_data = json.load(f)
            
            if password == user_data["password"]:
                speak("Capture confirmed. Proceeding with capture.")
                capture_image()
                analyze_image()
                break
        speak("Incorrect password. Please try again.")

# Function to analyze the captured image
def analyze_image():
    image_path = "captured_image.jpg"
    
    def encode_image_to_base64(image_path):
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')
    
    MyEncodedImage = encode_image_to_base64(image_path)
    api_key = os.getenv("OPENAI_API_KEY")  

    if not api_key:
        speak("API key not found.")
        return
    
    question = "Please analyze and describe this image in detail for visually impaired individuals."
    RuleInstructions = "You are a helpful assistant, answer with a detailed description."
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    
    payload = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": RuleInstructions},
            {"role": "user", "content": [
                {"type": "text", "text": question},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{MyEncodedImage}", "detail": "auto"}}
            ]}
        ],
        "max_tokens": 300
    }
    
    response = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=payload)
    response_dict = response.json()
    
    if 'choices' in response_dict:
        message_content = response_dict['choices'][0]['message']['content']
        print("AI Response:", message_content)
        speak(message_content)
    else:
        print("Error: 'choices' not found in the response.")
        if 'error' in response_dict:
            print("Error Message:", response_dict['error']['message'])

# Main function
def main():
    speak("Welcome to SightSpeak System. Would you like to register or login?")
    print("Welcome to SightSpeak System. Would you like to register or login?")
    action = recognize_speech()
    
    if action:
        if "register" in action.lower():
            register_user()
        elif "login" in action.lower():
            login_user()
        else:
            speak("I didn't understand that. Please say register or login.")
            print("I didn't understand that. Please say register or login.")

if __name__ == "__main__":
    main()
