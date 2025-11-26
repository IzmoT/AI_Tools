# **Multi-Source RAG Assistant**

An advanced AI-powered knowledge base application. This tool allows users to ingest information from **multiple sources simultaneously** (PDF documents and Web URLs) and interact with the combined knowledge using a chat interface.

It leverages the **RAG (Retrieval-Augmented Generation)** architecture to ground LLM responses in user-provided data.

## **Features**

* **Multi-File Support:** Upload and process multiple PDF documents at once.  
* **Web Scraping Integration:** Ingest content directly from live URLs using LangChain's WebBaseLoader.  
* **Unified Vector Store:** Combines data from disparate sources into a single FAISS index for holistic querying.  
* **Interactive UI:** Built with Streamlit for a seamless user experience.

## **Tech Stack**

* **Frontend:** Streamlit  
* **Orchestration:** LangChain  
* **LLM:** OpenAI GPT-3.5 / GPT-4  
* **Vector Database:** FAISS (Facebook AI Similarity Search)  
* **Parsers:** PyPDF, BeautifulSoup4

## **Installation**

1. Clone the repository.  
2. Install dependencies:  
   pip install \-r requirements.txt

## **Usage**

1. **Run the application:**  
   streamlit run rag\_document\_assistant.py

   *(Windows users: python \-m streamlit run rag\_document\_assistant.py)*  
2. **Configuration (Sidebar):**  
   * Enter your OpenAI API Key (or set OPENAI\_API\_KEY env variable).  
   * **Upload PDFs:** Select one or multiple files.  
   * **Add URL:** Paste a website link (e.g., a documentation page or news article).  
   * Click **"Process Data"**.  
3. Chat:  
   Once the system confirms "Knowledge base created", ask questions like:  
   * "Summarize the PDF and the website content."  
   * "What are the differences between the document and the web article?"

## **Troubleshooting**

* **URL Errors:** Some websites block automated scrapers. If a URL fails, try a different site (e.g., Wikipedia).  
* **Memory:** Processing extremely large PDFs may require more RAM.