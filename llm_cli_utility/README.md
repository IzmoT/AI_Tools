# **LLM CLI Utility**

A versatile command-line interface tool that allows you to ingest content from various file formats (PDF, DOCX, CSV, HTML, Text) or URLs, and process them using OpenAI's Large Language Models.

This utility streamlines the process of summarizing documents, extracting specific information, or analyzing content from multiple sources simultaneously directly from your terminal.

## **Features**

* **Multi-Format Support:** Leverages markitdown to read and convert PDF, Word, Excel, CSV, HTML, and text files.  
* **URL Processing:** Can fetch and process content directly from web URLs.  
* **Custom Queries:** Allows users to define specific prompts (e.g., "Summarize this", "Find all dates", "Critique the argument").  
* **Batch Processing:** Accepts multiple input files or URLs in a single command.  
* **File Output:** Option to save the LLM's response directly to a text file.  
* **Citation Support:** Built-in flag to request citations in the generated response.

## **Prerequisites**

* Python 3.8 or higher  
* An OpenAI API Key

## **Installation**

1. **Clone the repository:**  

2. **Install dependencies:**  
   pip install \-r requirements.txt

3. Set up the API Key:  
   The tool uses the official OpenAI client, which looks for the OPENAI\_API\_KEY environment variable.  
   * **Windows (Command Prompt):**  
     set OPENAI\_API\_KEY=your\_actual\_api\_key\_here

   * **Mac/Linux:**  
     export OPENAI\_API\_KEY="your\_actual\_api\_key\_here"

## **Usage**

Basic syntax:

python llm\_cli\_utility.py \[inputs...\] \[options\]

### **Examples**

**1\. Summarize a local PDF file (Default behavior):**

python llm\_cli\_utility.py document.pdf

**2\. Ask a specific question about a website:**

python llm\_cli\_utility.py \[https://example.com/article\](https://example.com/article) \-q "What are the main arguments against the proposed policy?"

**3\. Combine multiple files and save the output:**

python llm\_cli\_utility.py notes.txt report.docx \-q "Combine these into a cohesive executive summary" \-f summary.txt

**4\. Request citations with verbose logging:**

python llm\_cli\_utility.py study.pdf \-c \-v

## **Options**

| Flag | Long Flag | Description |
| :---- | :---- | :---- |
| inputs |  | Space-separated list of file paths or URLs to process. |
| \-f | \--file | Path to a file where the output should be written. |
| \-q | \--query | The prompt to send to the LLM (Default: "Summarize the following content:"). |
| \-c | \--citations | Appends an instruction to include citations in the response. |
| \-v | \--verbose | Enables verbose output (logs processing steps to stderr). |

## **Dependencies**

* openai \- For interacting with GPT models.  
* markitdown \- For converting various file formats into text.

## **Disclaimer**

Ensure you have the necessary rights to process the input documents and URLs. API usage costs apply according to OpenAI's pricing.