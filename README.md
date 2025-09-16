Nexus: The AI Eye & Voice Assistant
🏆 Winner of the 2025 College Project Exhibition (1st Prize) 🏆

Nexus is a hands-free computer control system designed to bridge the digital divide for individuals with severe motor disabilities. It uses a standard webcam and microphone to translate head movements and voice commands into direct mouse control, clicks, and scrolling.

This project was built with Python using open-source AI libraries to provide a powerful, low-cost assistive technology solution that is accessible to everyone.

Core Features
Voice-Activated Control: The system is toggled on and off with the simple wake word, "Hi Nexus."

Head-Tracked Mouse Movement: The cursor's position is controlled by the user's head movements, tracked in real-time.

Comprehensive Voice Commands:

Clicks: "Nexus left click" / "Nexus right click"

Scrolling: "Nexus scroll up" / "Nexus scroll down"

Precise Nudging: "Nexus move left/right/up/down" for fine-grained cursor adjustments.

Visual Feedback System: On-screen indicators (circles for clicks, arrows for scrolls) provide clear, real-time confirmation of actions.

Performance Optimized: Uses a frame-skipping algorithm to ensure smooth operation even on standard hardware.

Technology Stack
Python: The core programming language.

OpenCV: For capturing and processing the live video feed.

MediaPipe (by Google): For the AI-powered, real-time face landmark detection.

PyAutoGUI: For programmatically controlling the system's mouse cursor.

SpeechRecognition & PyAudio: For processing microphone input and interpreting voice commands.

Setup & Installation
To run this project on your local machine, follow these steps:

Clone the repository:

git clone [https://github.com/your-username/Nexus-AI-Assistant.git](https://github.com/your-username/Nexus-AI-Assistant.git)

Navigate to the project directory:

cd Nexus-AI-Assistant

Install the required libraries:

pip install -r requirements.txt

(Note: On macOS, you may need to install PortAudio first (brew install portaudio) before installing PyAudio.)

Run the application:

python Nexus.py

License
This project is licensed under the MIT License. See the LICENSE file for details.

