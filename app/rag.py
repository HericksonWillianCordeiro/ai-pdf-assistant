from pypdf import PdfReader

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.vectorstores import Chroma

from langchain_community.embeddings import HuggingFaceEmbeddings

from langchain_openai import ChatOpenAI


def extract_text_from_pdf(pdf_path):

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    return text


def create_vector_store(text):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = text_splitter.split_text(text)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = Chroma.from_texts(
        chunks,
        embedding=embeddings,
        persist_directory="chroma_db"
    )

    return len(chunks)

def ask_question(question):

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )

    docs = vector_store.similarity_search(question, k=3)

    context = "\n".join([doc.page_content for doc in docs])

    llm = ChatOpenAI(
        api_key="YOUR_OPENAI_API_KEY",
        temperature=0
    )git status

    prompt = f"""
    Use o contexto abaixo para responder a pergunta.

    Contexto:
    {context}

    Pergunta:
    {question}
    """

    response = llm.invoke(prompt)

    return response.content
