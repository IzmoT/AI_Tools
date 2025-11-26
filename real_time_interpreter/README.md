# **AI Real-Time Voice Interpreter**

A "universal translator" tool that captures audio from your microphone, transcribes it, translates it into a target language, and speaks the translation back to you using synthesized voice.

This project demonstrates the power of chaining multiple AI models (Speech-to-Text, LLM Translation, and Text-to-Speech) to create a seamless conversation aid.

## **Features**

* **Audio Recording:** Captures voice input directly using PyAudio.  
* **Speech-to-Text:** Transcribes spoken audio using OpenAI's **Whisper** model.  
* **Translation:** Translates the transcript to any requested language using **GPT-3.5-turbo**.  
* **Text-to-Speech:** Converts the translated text back into lifelike audio using OpenAI's **TTS-1** model.  
* **Playback:** Automatically plays the translated audio using playsound.

## **Prerequisites**

* Python 3.8 or higher  
* An OpenAI API Key  
* A working microphone and speakers

### **System Dependencies**

This project relies on PyAudio and playsound, which may require system-level tools:

* **Windows:** Usually installs automatically via pip.  
* **macOS:** Requires PortAudio: brew install portaudio  
* **Linux:** Requires development headers: sudo apt-get install python3-pyaudio portaudio19-dev python3-dev

## **Installation**

1. **Clone the repository:**  

2. **Install dependencies:**  
   pip install \-r requirements.txt

3. Set up the API Key:  
   Set your OpenAI API key as an environment variable.  
   * **Windows (Command Prompt):**  
     set OPENAI\_API\_KEY=your\_actual\_api\_key\_here

   * **Mac/Linux:**  
     export OPENAI\_API\_KEY="your\_actual\_api\_key\_here"

## **Usage**

Run the script from the terminal:

python interpreter.py

1. **Configuration:** The script will ask for:  
   * Source language (e.g., "English")  
   * Target language (e.g., "Spanish")  
   * Recording duration (in seconds)  
2. **Speak:** When it says Recording..., speak clearly into the microphone.  
3. **Result:** The script will print the transcription and translation, and then play the spoken translation audio.

## **Dependencies**

* requests \- For making HTTP calls to OpenAI API.  
* pyaudio \- For microphone recording.  
* playsound \- For audio playback.

## **Troubleshooting**

* **Error: "Please set the OPENAI\_API\_KEY..."**: Ensure you have set the environment variable correctly as shown in the Installation section.  
* **Audio issues:** If playsound fails on some systems, ensure your audio drivers are up to date or try installing an older version (pip install playsound==1.2.2).