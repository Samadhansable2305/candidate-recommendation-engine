import os
from langchain_community.document_loaders import PyPDFLoader

def main():
    # 1. Define the path to a single resume PDF
    pdf_path = "../data/resumes/amogh_shukla.pdf"
    
    # Check if the file exists
    if not os.path.exists(pdf_path):
        print(f"Error: Could not find {pdf_path}")
        print("Make sure you run this script from inside the 'scripts' folder.")
        return

    print(f"Loading PDF from: {pdf_path}...\n")
    
    # 2. Initialize the PyPDFLoader
    # The PyPDFLoader is a utility from LangChain that reads a PDF file
    # and converts it into "Documents" (objects containing the text and metadata).
    loader = PyPDFLoader(pdf_path)
    
    # 3. Load the document
    pages = loader.load()
    
    print(f"Successfully loaded {len(pages)} page(s).\n")
    
    # 4. Print the text of the first page to see what it extracted
    if len(pages) > 0:
        first_page = pages[0]
        print("--- EXTRACTED TEXT (First 500 characters) ---")
        # We slice [:500] so we don't flood the terminal with text
        print(first_page.page_content[:500])
        print("\n---------------------------------------------")
        
        print("\n--- METADATA ---")
        # Metadata automatically captures the source file path and page number
        print(first_page.metadata)

if __name__ == "__main__":
    main()
