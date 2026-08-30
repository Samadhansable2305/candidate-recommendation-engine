import os
import re
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

def clean_text(text: str) -> str:
    """
    Cleans the extracted text by removing excessive newlines and spaces.
    Resumes often have weird formatting when parsed from PDFs.
    """
    # Replace multiple newlines with a single space or newline
    text = re.sub(r'\n+', '\n', text)
    # Replace multiple spaces with a single space
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def main():
    # 1. Load ALL PDFs from the directory instead of hardcoding one file
    resume_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data', 'resumes'))
    
    if not os.path.exists(resume_dir):
        print(f"Error: Directory {resume_dir} not found.")
        return

    print(f"Loading all PDFs from: {resume_dir}...\n")
    
    # PyPDFDirectoryLoader automatically handles reading every PDF in a folder
    loader = PyPDFDirectoryLoader(resume_dir)
    documents = loader.load()
    
    print(f"Successfully loaded {len(documents)} pages from all resumes.\n")
    
    # 2. Clean the text inside each Document
    for doc in documents:
        doc.page_content = clean_text(doc.page_content)
        
    # 3. Chunking the text
    # LLMs have token limits, and Vector DBs search better on smaller chunks.
    # RecursiveCharacterTextSplitter tries to split on paragraphs (\n\n), then sentences (\n), then words.
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,       # Max size of each chunk (in characters, not tokens)
        chunk_overlap=200,     # Overlap between chunks to preserve context (e.g., a sentence split in half)
        length_function=len,
        is_separator_regex=False,
    )
    
    # Split the cleaned documents into chunks
    chunks = text_splitter.split_documents(documents)
    
    print(f"Split the resumes into {len(chunks)} total chunks.\n")
    
    # 4. Print the first couple of chunks to see the result
    for i in range(min(2, len(chunks))):
        print(f"--- CHUNK {i+1} ---")
        print(f"Source file: {chunks[i].metadata.get('source')}")
        print(f"Content:\n{chunks[i].page_content}")
        print("-" * 50 + "\n")

if __name__ == "__main__":
    main()
