import os
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

def main():
    print("--- Step 3: Embeddings and Vector Database ---\n")
    
    # 1. Initialize the Embedding Model
    # An embedding model takes text and turns it into a list of numbers (a vector).
    # We use a popular, free, open-source model: all-MiniLM-L6-v2
    print("Loading HuggingFace Embedding model (this might take a few seconds to download the first time)...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    # Let's test the embedding to see what it looks like
    test_text = "I am a Python Developer"
    vector = embeddings.embed_query(test_text)
    
    print(f"\nThe phrase '{test_text}' was converted into a vector of {len(vector)} numbers!")
    print(f"Here are the first 5 numbers of that vector: {vector[:5]}\n")

    # 2. Setup the Vector Database (ChromaDB)
    # ChromaDB will store these vectors so we can perform "semantic search" later.
    db_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data', 'chroma_step3'))
    
    # We will create a few dummy "resume chunks" manually for this test
    dummy_chunks = [
        Document(page_content="Expert in Python, FastAPI, and PostgreSQL. 5 years experience.", metadata={"source": "resume1.pdf"}),
        Document(page_content="Frontend developer specializing in React and Tailwind CSS.", metadata={"source": "resume2.pdf"}),
        Document(page_content="AI Engineer building RAG pipelines using LangChain and Llama.", metadata={"source": "resume3.pdf"})
    ]
    
    print(f"Creating a new ChromaDB instance at {db_dir}...")
    # This automatically embeds the texts and stores them in the DB
    vector_db = Chroma.from_documents(
        documents=dummy_chunks,
        embedding=embeddings,
        persist_directory=db_dir
    )
    
    # 3. Perform a Semantic Search!
    query = "Looking for someone to build a backend API in Python."
    print(f"\n--- SEMANTIC SEARCH ---")
    print(f"Query: '{query}'")
    
    # We ask the DB for the top 2 closest matches
    results = vector_db.similarity_search(query, k=2)
    
    print("\nTop Matches Found:")
    for idx, doc in enumerate(results):
        print(f"Match {idx+1} (Source: {doc.metadata['source']}): {doc.page_content}")

if __name__ == "__main__":
    main()
