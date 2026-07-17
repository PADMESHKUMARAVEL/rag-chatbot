from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_pdf(pdf_path: str):
    """
    Load a PDF and return LangChain Document objects.
    """
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    return documents


def load_and_split_pdf(pdf_path: str):
    """
    Load a PDF and split it into smaller chunks.
    """
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    return chunks