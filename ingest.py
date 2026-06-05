import os
import glob
import shutil
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import MarkdownHeaderTextSplitter
from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

headers_to_split_on = [
    ("#", "Policy_Name"),
    ("##", "Chapter"),
    ("###", "Article")
]
markdown_splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)

def build_vector_db():
    print("Scanning data directory...")
    md_files = glob.glob("./data/*.md")
    
    if not md_files:
        print("Error: No .md files found in ./data directory.")
        return

    all_splits = []
    
    for file_path in md_files:
        print(f"Processing: {file_path}")
        loader = TextLoader(file_path, encoding='utf-8')
        doc = loader.load()[0]
        splits = markdown_splitter.split_text(doc.page_content)
        all_splits.extend(splits)
    
    print(f"Total chunks created: {len(all_splits)}")
    
    print("Loading embedding model (all-MiniLM-L6-v2)...")
    embeddings = HuggingFaceEmbeddings(
    model_name="paraphrase-multilingual-MiniLM-L12-v2", # MÔ HÌNH CHUYÊN TIẾNG VIỆT
    model_kwargs={'device': 'mps'} # Hoặc 'cpu' tùy máy bạn
    )
    
    if os.path.exists("./chroma_db"):
        shutil.rmtree("./chroma_db")
        
    print("Saving data to ChromaDB...")
    Chroma.from_documents(
        documents=all_splits, 
        embedding=embeddings, 
        persist_directory="./chroma_db"
    )
    
    print("Success: Vector database created at ./chroma_db")

if __name__ == "__main__":
    build_vector_db()