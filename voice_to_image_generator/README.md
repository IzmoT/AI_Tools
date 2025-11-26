# **Voice-to-Image Generator**

An interactive AI tool that turns your spoken words into digital art. This application records audio from your microphone, transcribes it using OpenAI's Whisper model, and generates a corresponding image using DALL-E 3\.

## **Features**

* **Voice Activation:** Records audio directly from your microphone.  
* **Speech-to-Text:** Uses OpenAI's state-of-the-art **Whisper** model to accurately transcribe spoken prompts.  
* **Image Generation:** Generates high-quality visuals based on the transcribed text using **DALL-E 3**.  
* **Automatic Saving:** Downloads and saves the generated image locally.

## **Prerequisites**

* Python 3.8 or higher  
* An OpenAI API Key with access to Whisper and DALL-E models.  
* A working microphone.

### **System Dependencies (Important)**

This project uses PyAudio, which requires PortAudio to be installed on your system.

* **Windows:** Usually installs automatically with pip.  
* **macOS:** brew install portaudio  
* **Linux (Ubuntu/Debian):** sudo apt-get install python3-pyaudio portaudio19-dev

## **Installation**

1. **Clone the repository:**  

2. **Install Python dependencies:**  
   pip install \-r requirements.txt

3. Set up the API Key:  
   Set your OpenAI API key as an environment variable.  
   * **Windows (Command Prompt):**  
     set OPENAI\_API\_KEY=your\_actual\_api\_key\_here

   * **Mac/Linux:**  
     export OPENAI\_API\_KEY="your\_actual\_api\_key\_here"

## **Usage**

Run the script from the terminal:

python voice\_image\_generator.py

1. The tool will start recording immediately. You will see: Recording... Speak your image prompt.  
2. Speak your description clearly (e.g., "A futuristic city floating in the clouds at sunset").  
3. Wait for 10 seconds (default recording duration).  
4. The script will:  
   * Transcribe your speech.  
   * Print the transcribed text.  
   * Generate the image URL.  
   * Save the image as generated\_image.png.

## **Dependencies**

* openai \- For accessing Whisper and DALL-E models.  
* pyaudio \- For microphone input and audio recording.  
* requests \- For downloading the generated image.

## **Configuration**

You can adjust the recording duration in the code by modifying the duration parameter in the record\_audio function call:

record\_audio(audio\_file, duration=10) \# Change 10 to desired seconds  
