# **AI Product Description & Slogan Generator**

A command-line tool that leverages Google's Gemini Vision capabilities to analyze images and generate professional product descriptions and creative marketing slogans. This tool is designed to streamline content creation for e-commerce and marketing materials.

## **Features**

* **Visual Analysis:** Uses the gemini-2.5-flash multimodal model to "see" and understand product details from images.  
* **Dual Output:** Generates both a detailed technical description and a catchy marketing slogan for each item.  
* **Flexible Input:** Supports both interactive mode (prompts user for input) and command-line arguments for automation.  
* **Context Aware:** Allows users to add specific context or keywords (e.g., "target audience is teenagers") to guide the AI's generation.  
* **Multi-Image Support:** Can process multiple image paths in a single run.

## **Prerequisites**

* Python 3.8 or higher  
* A Google Cloud Project with the Gemini API enabled.  
* A Google GenAI API Key.

## **Installation**

1. **Clone the repository:**  

2. **Install dependencies:**  
   pip install \-r requirements.txt

3. Set up the API Key:  
   You can provide the key via command-line argument, input it interactively, or set it as an environment variable (recommended for security):  
   * **Windows (Command Prompt):**  
     set GEMINI\_API\_KEY=your\_actual\_api\_key\_here

   * **Mac/Linux:**  
     export GEMINI\_API\_KEY="your\_actual\_api\_key\_here"

## **Usage**

You can run the script in two ways:

### **1\. Interactive Mode**

Simply run the script without arguments. It will prompt you for the API key (if not set in env), image paths, and optional context.

python image\_description\_generator.py

### **2\. Command Line Arguments**

Ideal for automation or quick execution.

**Basic example:**

python image\_description\_generator.py \--images product1.jpg

**Advanced example with multiple images and context:**

python image\_description\_generator.py \--images shoe\_front.jpg shoe\_side.png \--user\_text "Emphasize durability and eco-friendly materials"

**Providing API key directly (use with caution):**

python image\_description\_generator.py \--images watch.jpg \--api\_key YOUR\_API\_KEY

## **Arguments**

| Argument | Description |
| :---- | :---- |
| \--images | List of file paths to the images you want to analyze. |
| \--user\_text | Additional context or specific instructions for the AI (e.g., brand tone). |
| \--api\_key | Your Google GenAI API key. |

## **Dependencies**

* google-genai \- For interacting with the Gemini API.

## **Disclaimer**

This tool utilizes a Large Language Model (LLM) for content generation. While the vision capabilities are advanced, verify all generated product details and claims before publishing.