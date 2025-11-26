# **AI Scientific Article Generator**

An automated tool that leverages Google's Gemini AI to generate structured scientific articles based on a user-provided topic. The tool creates a comprehensive article with citations and converts it directly into both Markdown and PDF formats.

## **Features**

* **AI-Powered Content:** Uses Google's gemini-2.5-flash model to generate high-quality academic text.  
* **Structured Output:** Generates articles with an Abstract, Introduction, Body (with subchapters), Conclusion, and APA References.  
* **Dual Format:** Saves the output as a raw Markdown file (.md) and a formatted PDF document (.pdf).  
* **Citation Support:** Instructs the AI to include in-text citations and a reference list in APA style.

## **Prerequisites**

* Python 3.8 or higher  
* A Google Cloud Project with the Gemini API enabled.  
* A Google GenAI API Key.

## **Installation**

1. **Clone the repository:**  

2. Install dependencies:   
   pip install \-r requirements.txt

3. Set up the API Key:  
   You need to set your Google API key as an environment variable before running the script.  
   * **Windows (Command Prompt):**  
     set GOOGLE\_API\_KEY=your\_actual\_api\_key\_here

   * **Mac/Linux:**  
     export GOOGLE\_API\_KEY="your\_actual\_api\_key\_here"

## **Usage**

Run the script from the terminal:

python scientific\_article\_generator.py

1. The program will ask: Enter topic for scientific article:  
2. Type your topic (e.g., "The impact of microplastics on marine ecosystems") and press Enter.  
3. The script will generate:  
   * scientific\_article.md (Editable text version)  
   * scientific\_article.pdf (Final document)

## **Dependencies**

* google-genai \- For interacting with the Gemini API.  
* markdown \- For converting Markdown text to HTML.  
* xhtml2pdf \- For rendering HTML into a PDF file.

## **Disclaimer**

This tool uses a Large Language Model (LLM). While it aims for accuracy, generated content (including citations and facts) may be hallucinated or incorrect. Always verify the information and references for academic rigor.