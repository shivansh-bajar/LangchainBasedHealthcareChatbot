import os
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Pinecone
from langchain.embeddings import OpenAIEmbeddings
import pinecone

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

OPENAI_KEY = os.getenv("OPENAI_API_KEY")
PINECONE_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_ENV = os.getenv("PINECONE_ENV")

os.environ["OPENAI_API_KEY"] = OPENAI_KEY
pinecone.init(api_key=PINECONE_KEY, environment=PINECONE_ENV)
index_name = "healthcare-docs"

# Load PDFs from documents/
pdf_files = [f"documents/{f}" for f in os.listdir("documents") if f.endswith(".pdf")]

documents = []
for file in pdf_files:
    loader = PyPDFLoader(file)
    docs = loader.load()
    documents.extend(docs)

# Split into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = []
for doc in documents:
    split_texts = text_splitter.split_text(doc.page_content)
    for t in split_texts:
        chunks.append({"text": t, "metadata": {"source": doc.metadata.get("source", file)}})

# Embed & push to Pinecone
embeddings = OpenAIEmbeddings()
vectorstore = Pinecone.from_texts(
    [c["text"] for c in chunks],
    embedding=embeddings,
    metadatas=[c["metadata"] for c in chunks],
    index_name=index_name
)

print("Documents ingested and indexed successfully!")
