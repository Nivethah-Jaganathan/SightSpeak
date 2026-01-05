# SightSpeak: Sight Assistance for People with Visual Impairments

**SightSpeak** is a web-based **AI-IoT Proof of Concept (POC)** designed to provide real-time environmental awareness for visually impaired individuals. By combining **Computer Vision**, **Large Language Models (LLMs)**, and **Voice Interaction**, the system acts as digital eyes, narrating the physical world through a hands-free interface.

## 🏗️ 3-Tier Architecture
The project is architected into three distinct layers to ensure scalability and separation of logic:
1. **Presentation Tier:** A responsive web dashboard (HTML/CSS/JS) for user interaction.
2. **Application Tier:** A Flask-based backend server that orchestrates data flow and processes system logs.
3. **AI/IoT Tier:** Local OpenCV hardware integration and cloud-based AI processing (OpenAI & Google Cloud).

## 🚀 Key Features
- **Voice-to-Command Interface:** Full system control via speech recognition.
- **AI Scene Description:** Detailed environmental analysis using GPT-4o-mini Vision.
- **Real-Time Web Logging:** Live streaming of system status to the web dashboard.
- **Secure Authentication:** Voice-based registration and login system.

## 🛠️ Tech Stack
- **Languages:** Python, JavaScript, HTML, CSS
- **Frameworks:** Flask
- **APIs:** OpenAI Vision API, Google Speech-to-Text, gTTS
- **Tools:** OpenCV, Pygame, Subprocess, Dotenv