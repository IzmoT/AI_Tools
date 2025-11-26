import streamlit as st
import os
import tempfile
from langchain_community.document_loaders import PyPDFLoader, WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

# --- Configuration ---
st.set_page_config(page_title="Multi-Source AI Assistant", page_icon="🧠", layout="wide")

# --- Custom CSS for Modern UI ---
st.markdown("""
    <style>
    /* Import modern font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Centered clean header */
    .main-header {
        text-align: center;
        margin-bottom: 2rem;
    }
    .main-header h1 {
        font-weight: 700;
        color: #1E1E1E;
        letter-spacing: -0.5px;
    }
    .main-header p {
        font-size: 1.1rem;
        color: #666;
    }
    
    /* Modern buttons */
    div.stButton > button {
        border-radius: 8px;
        padding: 0.5rem 1rem;
        font-weight: 600;
        border: none;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 6px rgba(0,0,0,0.15);
    }
    
    /* Card-like look for sidebar */
    [data-testid="stSidebar"] {
        background-color: #f8f9fa;
        border-right: 1px solid #eee;
    }
    </style>
""", unsafe_allow_html=True)

# --- Header Section ---
with st.container():
    st.markdown("""
        <div class="main-header">
            <h1>🧠 Multi-Source AI Assistant</h1>
            <p>Combine knowledge from <b>PDF documents</b> and <b>Websites</b> into one intelligent chat.</p>
        </div>
    """, unsafe_allow_html=True)

# --- Sidebar: Settings & Data Ingestion ---
with st.sidebar:
    st.title("⚙️ Configuration")
    
    # API Key Logic (Cleaner UI)
    env_api_key = os.getenv("OPENAI_API_KEY")
    
    if env_api_key:
        with st.expander("🔐 API Key Settings", expanded=False):
            st.success("API Key loaded from environment")
            api_key = env_api_key
    else:
        with st.expander("🔐 API Key Settings", expanded=True):
            api_key = st.text_input("OpenAI API Key", type="password", help="Get your key from platform.openai.com")
            if api_key:
                os.environ["OPENAI_API_KEY"] = api_key

    st.divider()
    
    st.subheader("📂 Data Sources")
    
    # Multiple PDF Upload
    uploaded_files = st.file_uploader(
        "Upload PDF files", 
        type="pdf", 
        accept_multiple_files=True,
        help="Select one or more PDF documents."
    )
    
    # URL Input
    target_url = st.text_input("Add a Website URL", placeholder="https://example.com")

    st.markdown("---")
    
    # Process Button (Full width)
    process_btn = st.button("🚀 Process Data", type="primary", use_container_width=True)
    
    if not api_key:
         st.warning("⚠️ Please enter API Key to start.")

# --- Logic: Data Processing ---

def get_pdf_documents(uploaded_files):
    """Loads text from multiple PDF files."""
    documents = []
    for file in uploaded_files:
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
                tmp_file.write(file.getvalue())
                tmp_path = tmp_file.name
            
            loader = PyPDFLoader(tmp_path)
            documents.extend(loader.load())
            os.unlink(tmp_path)
        except Exception as e:
            st.error(f"Error reading {file.name}: {e}")
    return documents

def get_url_document(url):
    """Loads text from a website URL."""
    try:
        loader = WebBaseLoader(url)
        return loader.load()
    except Exception as e:
        st.error(f"Error fetching URL: {e}")
        return []

def create_vectorstore(raw_documents):
    """Splits text and creates the FAISS vector index."""
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    splits = text_splitter.split_documents(raw_documents)
    
    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_documents(documents=splits, embedding=embeddings)
    return vectorstore

# --- Application Flow ---

if api_key:
    # Trigger processing only when button is clicked
    if process_btn:
        with st.spinner("Processing data sources..."):
            all_documents = []
            
            # 1. Process PDFs
            if uploaded_files:
                pdf_docs = get_pdf_documents(uploaded_files)
                all_documents.extend(pdf_docs)
                st.toast(f"Loaded {len(uploaded_files)} PDF files.", icon="📄")
            
            # 2. Process URL
            if target_url:
                url_docs = get_url_document(target_url)
                all_documents.extend(url_docs)
                st.toast("URL loaded successfully.", icon="🌐")

            # 3. Create Vector Store
            if all_documents:
                st.session_state.vectorstore = create_vectorstore(all_documents)
                st.success("✅ Knowledge base created! You can now chat.")
            else:
                st.warning("Please upload files or provide a URL first.")

    # --- Chat Interface ---
    st.divider()
    
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if prompt := st.chat_input("Ask about your data..."):
        # Save and display user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate response
        with st.chat_message("assistant"):
            if "vectorstore" in st.session_state:
                llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
                retriever = st.session_state.vectorstore.as_retriever()
                
                system_prompt = (
                    "You are a knowledgeable assistant. Use the following context to answer the question. "
                    "If the answer is not in the context, state that you don't know. "
                    "Cite the source document if possible.\n\n"
                    "{context}"
                )
                
                prompt_template = ChatPromptTemplate.from_messages([
                    ("system", system_prompt),
                    ("human", "{input}"),
                ])

                question_answer_chain = create_stuff_documents_chain(llm, prompt_template)
                rag_chain = create_retrieval_chain(retriever, question_answer_chain)

                response = rag_chain.invoke({"input": prompt})
                answer = response["answer"]
                
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            else:
                if not uploaded_files and not target_url:
                     st.info("👋 Hi! Please upload documents or add a URL in the sidebar to get started.")
                else:
                    st.warning("Please click 'Process Data' to initialize the knowledge base.")