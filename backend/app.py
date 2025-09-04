from fastapi import FastAPI
from pydantic import BaseModel
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.vectorstores import Pinecone
from langchain.embeddings import OpenAIEmbeddings
from langchain.prompts import PromptTemplate
import pinecone
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_KEY = os.getenv("OPENAI_API_KEY")
PINECONE_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_ENV = os.getenv("PINECONE_ENV")

os.environ["OPENAI_API_KEY"] = OPENAI_KEY
pinecone.init(api_key=PINECONE_KEY, environment=PINECONE_ENV)

index_name = "healthcare-docs"
vectorstore = Pinecone.from_existing_index(index_name, embedding=OpenAIEmbeddings())
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

SAFE_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are a healthcare assistant. Only provide information based on verified medical sources.
Do NOT provide personal medical diagnosis or treatment advice.
Use the context below to answer the question.

Context:
{context}

Question:
{question}

Answer in a clear, concise manner, and cite the source from the context if possible.
"""
)

qa_chain = RetrievalQA.from_chain_type(
    llm=ChatOpenAI(model_name="gpt-4", temperature=0),
    retriever=retriever,
    chain_type_kwargs={"prompt": SAFE_PROMPT}
)

app = FastAPI()

class Query(BaseModel):
    question: str

@app.post("/ask")
def ask(query: Query):
    try:
        answer = qa_chain.run(query.question)
        return {"answer": answer}
    except Exception:
        return {"answer": "Sorry, I cannot provide an answer to this question."}
