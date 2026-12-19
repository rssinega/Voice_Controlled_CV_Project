# Voice-Controlled Computer Vision System

## Project Overview
A Python-based computer vision project that allows users to perform image processing, face detection, object detection, and live webcam operations using voice commands.

## Features
- Continuous voice command recognition
- Speech-to-Text (STT) using SpeechRecognition
- Text-to-Speech (TTS) using pyttsx3
- Grayscale, blur, rotate, and flip operations
- Image saving
- Face detection using Haar Cascade
- Object detection using YOLOv8
- Live webcam integration

## Speech-to-Text (STT) and Text-to-Speech (TTS)

- **Speech-to-Text:** Converts spoken voice commands into text using SpeechRecognition and Google speech recognition.
- **Text-to-Speech:** Converts response messages into spoken audio using pyttsx3.

## Tools and Technologies
- Python
- OpenCV
- YOLOv8
- SpeechRecognition
- pyttsx3
- Haar Cascade
- VS Code

## Project Structure
```text
voice_cv/
├── voice.py
├── flower.webp
├── yolov8n.pt
└── README.md
```

## Installation
Install the required libraries using Python 3.12.

```powershell
py -3.12 -m pip install opencv-python SpeechRecognition pyttsx3 PyAudio ultralytics
```

## How to Run
```powershell
py -3.12 voice.py
```

## Voice Commands

| Command | Function |
|---|---|
| Open image | Display original image |
| Gray scale | Convert image to grayscale |
| Blur | Apply blur |
| Rotate | Rotate image |
| Flip | Flip image |
| Save image | Save image |
| Scan image | Detect objects using YOLOv8 |
| Hello | Detect human faces |
| Open camera | Start live webcam |
| Exit | Stop the program |

Press `q` to close the webcam window. If voice-based camera exit is implemented, use the corresponding voice command.

## Working Process
1. Capture voice input through the microphone.
2. Convert speech into text using Speech-to-Text (STT).
3. Identify the requested command.
4. Perform the corresponding computer vision operation.
5. Display the output and provide voice feedback using Text-to-Speech (TTS).

## Notes
- Internet access is required for Google-based speech recognition.
- The YOLOv8 model may download automatically on the first run.
- A working microphone and webcam are required.

## Project Outcome
Developed a voice-controlled computer vision system integrating speech recognition, image processing, face detection, object detection, and live webcam functionality.
