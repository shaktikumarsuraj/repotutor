from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter, Language
from langchain_chroma import Chroma
from src.config import get_embeddings

VECTORSTORE_DIR = "./vectorstore"
COLLECTION_NAME = "repotutor"

def build_vectorstore(data_dir: str = "./data"):
    all_chunks = []

    for file_path in Path(data_dir).rglob("*"):
        if not file_path.is_file():
            continue

        ext = file_path.suffix.lower()

        if ext == ".pdf":
            # TODO 1: PyPDFLoader se file load karo aur RecursiveCharacterTextSplitter (chunk_size=1000, chunk_overlap=150) se split karo
            loader= PyPDFLoader(str(file_path))
            docs= loader.load()
            splitter= RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200,
                separators=['\n\n','\n','. ',' ','']
            )
            chunks= splitter.split_documents(docs)
            

        elif ext == ".py":
            # TODO 2: TextLoader se load karo (encoding="utf-8")
            # aur RecursiveCharacterTextSplitter.from_language(language=Language.PYTHON, chunk_size=1000, chunk_overlap=150) se split karo
            loader=TextLoader(str(file_path),encoding='utf-8')
            docs= loader.load()
            splitter= RecursiveCharacterTextSplitter.from_language(language=Language.PYTHON,chunk_size=1000, chunk_overlap=150 )
            chunks=splitter.split_documents(docs)
        else:
            continue

        # Metadata add karna (ye main likh de raha hoon)
        for chunk in chunks:
            chunk.metadata["file_name"] =file_path.name
        all_chunks.extend(chunks)
        if not all_chunks:
            raise ValueError(f'no .pdf or .py file found inside {data_dir} , add atleast one file first') 

    # TODO 3: Chroma.from_documents(...) use karke all_chunks ko VECTORSTORE_DIR mein save karo (embedding=get_embeddings())
    
    vectorstore= Chroma.from_documents(
        documents=all_chunks,
        embedding=get_embeddings(),
        persist_directory=VECTORSTORE_DIR,
        collection_name= COLLECTION_NAME
    )
    
    return vectorstore


def get_retriever(k: int = 4):
    # TODO 4: Existing Chroma DB load karo (persist_directory=VECTORSTORE_DIR, embedding_function=get_embeddings())
    # aur .as_retriever(search_kwargs={"k": k}) return karo
    vector_str= Chroma(
        persist_directory=VECTORSTORE_DIR,
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings()
    )
    return vector_str.as_retriever(search_kwargs={'k':k})