import os
from dotenv import load_dotenv
from langchain_chroma import Chroma
from document_parser import list_all_folder
from document_load import load_documents_from_directory
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

chroma_db_path = os.getenv("DB_NAME", "chroma_db")

def create_or_load_chroma_database(chroma_db_path=chroma_db_path):
    """
    Create or load a Chroma database for document embeddings.

    Args:
        chroma_db_path (str): The path to the Chroma database directory.
        
    """
    if os.path.exists(chroma_db_path):
        print("Loading existing Chroma database...")
        vectorstore = Chroma(persist_directory=chroma_db_path, 
                            embedding_function=embeddings
                            )
        collection = vectorstore._collection
    else:
        print("Creating new Chroma database...")
        directory_path = list_all_folder()
        documents = load_documents_from_directory(directory_path)
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        split_documents = text_splitter.split_documents(documents)
        vectorstore = Chroma.from_documents(
            documents=split_documents, 
            embedding=embeddings,
            persist_directory=chroma_db_path
            )
        collection = vectorstore._collection
        count = collection.count()
        print(f"Number of documents in the collection: {count}")
    
    return vectorstore
        

if __name__ == "__main__":
    vectorstore = create_or_load_chroma_database(chroma_db_path=chroma_db_path)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 20, "score_threshold": 0.4})
    retrieved_document = retriever.invoke('Who is Samuel and tell me about Healthllm?')
    for doc in retrieved_document:
        # print(f"Document content: {doc.page_content}")
        print(f"Document metadata: {doc.metadata}")
    
