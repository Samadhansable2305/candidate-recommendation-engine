import os
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_chroma import Chroma

def main():
    print("--- Step 4: RAG Retrieval ---\n")
    
    # 1. Initialize the Embedding Model (must be same as Step 3)
    print("Loading HuggingFace Embedding model...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    # 2. Connect to the existing Vector Database
    db_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data', 'chroma_step3'))
    
    if not os.path.exists(db_dir):
        print(f"Error: Database directory {db_dir} not found. Please run step 3 first.")
        return

    print(f"Connecting to ChromaDB at {db_dir}...")
    vector_db = Chroma(
        persist_directory=db_dir,
        embedding_function=embeddings
    )
    
    # 3. Simulate an incoming new Job Description (JD)
    new_jd = """
    Job Title: Senior AI Engineer
    Required Skills: Python, LangChain, RAG pipelines, Llama models.
    Experience: 3+ years in AI/ML.
    """
    
    print("\n--- NEW JOB DESCRIPTION ---")
    print(new_jd.strip())
    
    # 4. Perform Retrieval (Search the pool for matching candidates)
    # In a real scenario, you would extract key skills from the JD to use as the query, 
    # but for simplicity, we will query using a summarized string.
    query = "AI Engineer experienced in Python, LangChain, RAG pipelines, and Llama."
    print(f"\n--- SEMANTIC SEARCH FOR CANDIDATES ---")
    print(f"Query: '{query}'")
    
    # Retrieve top 2 matches
    results = vector_db.similarity_search(query, k=2)
    
    print("\nRetrieved Candidates (Shortlist):")
    for idx, doc in enumerate(results):
        print(f"Candidate {idx+1} (Source: {doc.metadata['source']}): {doc.page_content}")

if __name__ == "__main__":
    main()
