from fastapi import FastAPI
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

app = FastAPI()

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

@app.get("/buscar")
def buscar(pergunta: str):

    docs = db.similarity_search(pergunta, k=4)

    resultados = []

    for d in docs:
        resultados.append({
            "documento": d.metadata.get("source"),
            "pagina": d.metadata.get("page"),
            "texto": d.page_content
        })

    return resultados