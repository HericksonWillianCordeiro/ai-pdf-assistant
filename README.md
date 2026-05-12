# 📄 AI PDF Assistant — RAG com IA Generativa

Sistema inteligente de leitura e consulta de documentos PDF utilizando arquitetura RAG (Retrieval-Augmented Generation), permitindo interação em linguagem natural com arquivos enviados.

---

## 🚀 Demonstração

- Upload de documentos PDF
- Processamento automático de texto
- Chat com o conteúdo do PDF
- Respostas geradas por IA baseadas no contexto real do documento

---

## 🧠 Como funciona (Arquitetura)

PDF → Extração de texto → Chunking → Embeddings → ChromaDB (Vector Store) → Recuperação de contexto → LLM (OpenAI) → Resposta em linguagem natural

---

## ⚙️ Funcionalidades

- Upload de PDFs via API
- Extração de texto com PyPDF
- Divisão inteligente de conteúdo (chunking)
- Geração de embeddings semânticos
- Armazenamento vetorial com ChromaDB
- Sistema RAG completo (retrieval + geração)
- API para perguntas em linguagem natural
- Respostas baseadas no contexto do documento

---

## 🛠️ Tecnologias utilizadas

Backend:
- Python
- FastAPI
- Uvicorn

IA / NLP:
- OpenAI API
- LangChain
- Sentence Transformers
- Embeddings semânticos

Banco vetorial:
- ChromaDB

Processamento de documentos:
- PyPDF

---

## 📌 Endpoints da API

POST /upload  
Envia um PDF para processamento e indexação no sistema vetorial.

POST /ask  

Exemplo de request:

{
  "question": "Resuma o documento"
}

---

## ▶️ Como rodar o projeto

1. Clonar o repositório  
git clone https://github.com/HericksonWillianCordeiro/ai-pdf-assistant  
cd ai-pdf-assistant  

2. Criar ambiente virtual  
python -m venv venv  
venv\Scripts\activate  

3. Instalar dependências  
pip install -r requirements.txt  

4. Rodar backend  
python -m uvicorn app.main:app --reload  

5. Acessar documentação  
http://127.0.0.1:8000/docs  

---

## 💡 Exemplo de uso

- Envie um PDF (contrato, artigo ou manual)
- Pergunte:
  - Qual o assunto do documento?
  - Resuma o conteúdo
  - Quais são os principais pontos?
- Receba respostas baseadas no conteúdo real do arquivo

---

## 🔥 Diferencial técnico

- Arquitetura RAG (Retrieval-Augmented Generation)
- Embeddings semânticos
- Vector Database (ChromaDB)
- Integração com LLM (OpenAI)
- Processamento de documentos em tempo real
- API backend estruturada com FastAPI

---

## 📈 Impacto do projeto

Este sistema simula aplicações reais usadas em empresas para:

- Análise inteligente de documentos
- Automação de conhecimento interno
- Assistentes virtuais corporativos
- Sistemas de busca semântica

---

## 👨‍💻 Autor

GitHub: https://github.com/HericksonWillianCordeiro 