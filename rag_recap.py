import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

print("Lendo documentos...")

folder = "./docs"
documents = []

for file in os.listdir(folder):
    if file.endswith(".pdf"):
        loader = PyPDFLoader(os.path.join(folder, file))
        documents.extend(loader.load())

print("Total de páginas:", len(documents))

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(documents)

print("Criando embeddings...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = FAISS.from_documents(chunks, embeddings)

print("\nAssistente da obra RECAP pronto!")

while True:
    pergunta = input("\nPergunta: ")

    docs = db.similarity_search(pergunta, k=4)

    print("\nTrechos encontrados:\n")

    for d in docs:
        print(d.page_content[:500])
        print("\n---\n")