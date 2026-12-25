from pathlib import Path
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from document_parser import list_all_folder
 
 
directory_path = list_all_folder()
def load_documents_from_directory(directory_path=directory_path):
    """
    Load documents from a specified directory using DirectoryLoader.

    Args:
        directory_path (str): The path to the directory containing documents.
        
    """
    complete_documents = []
    for folder_path, document_type in directory_path.items():
        print(f"Loading documents from folder: {folder_path} with document type: {document_type}")
        loader = DirectoryLoader(folder_path, glob="**/*.md", loader_cls=TextLoader, loader_kwargs={"encoding": "utf-8"})
        documents = loader.load()
        for doc in documents:
            original_source = doc.metadata.get("source", "")
            doc.metadata["file_name"] = Path(original_source).name if original_source else ""
            doc.metadata["folder"] = str(folder_path)
            doc.metadata["source"] = str(folder_path)
            doc.metadata["document_type"] = document_type
            complete_documents.append(doc)
    return complete_documents              

if __name__ == "__main__":
    directory_path = list_all_folder()
    print("Loading documents from directory...")
    documents = load_documents_from_directory(directory_path)
    print(f"Loaded {len(documents)} documents from the directory.")
