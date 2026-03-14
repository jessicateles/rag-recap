import os
import streamlit as st
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

st.title("Assistente da Obra RECAP")

INDEX_PATH = "faiss_index"


@st.cache_resource
def carregar_ou_criar_index():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    if os.path.exists(INDEX_PATH):

        st.write("Carregando banco vetorial existente...")

        db = FAISS.load_local(
            INDEX_PATH,
            embeddings,
            allow_dangerous_deserialization=True
        )

        return db

    st.write("Criando banco vetorial pela primeira vez...")

    folder = "C:/Users/jessi/OneDrive/RECAP_DOCUMENTOS"
    documents = []

    for file in os.listdir(folder):

        if file.endswith(".pdf"):

            loader = PyPDFLoader(os.path.join(folder, file))
            docs = loader.load()

            for d in docs:
                d.metadata["source"] = file

            documents.extend(docs)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    db = FAISS.from_documents(chunks, embeddings)

    db.save_local(INDEX_PATH)

    return db


db = carregar_ou_criar_index()

pergunta = st.text_input("Pergunte algo sobre os documentos:")

if pergunta:

    docs = db.similarity_search(pergunta, k=4)

    st.subheader("Resultados encontrados:")

    for d in docs:

        st.markdown(f"📄 **Documento:** {d.metadata.get('source')}")
        st.markdown(f"📑 **Página:** {d.metadata.get('page')}")

        st.write(d.page_content)

        st.write("---")