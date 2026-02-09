from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
import os
from app.core.config import settings


class RAGService:
    def __init__(self, client_id: str):
        self.client_id = client_id
        self.vector_store_path = f"data/vector_store/{client_id}"
        self.embeddings = OpenAIEmbeddings(api_key=settings.LLM_API_KEY)

        if os.path.exists(self.vector_store_path):
            self.vector_store = FAISS.load_local(
                self.vector_store_path,
                self.embeddings,
                allow_dangerous_deserialization=True
            )
        else:
            self.vector_store = None

    def ingest_documents(self):
        documents = []

        docs_path = f"data/documents/{self.client_id}"
        os.makedirs(docs_path, exist_ok=True)

        for file in os.listdir(docs_path):
            if file.endswith(".pdf"):
                category = file.split("_")[0]
                loader = PyPDFLoader(f"{docs_path}/{file}")

                for doc in loader.load():
                    documents.append(
                        Document(
                            page_content=doc.page_content,
                            metadata={
                                "source": file,
                                "category": category,
                                "client_id": self.client_id
                            }
                        )
                    )

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=100
        )

        chunks = splitter.split_documents(documents)

        self.vector_store = FAISS.from_documents(
            chunks,
            self.embeddings
        )

        self.vector_store.save_local(self.vector_store_path)

    def retrieve_context(self, query: str, category: str | None = None) -> str:
        if not self.vector_store:
            return ""

        if category:
            docs = self.vector_store.similarity_search(
                query,
                k=3,
                filter={"category": category}
            )
        else:
            docs = self.vector_store.similarity_search(query, k=3)

        return "\n".join([doc.page_content for doc in docs])