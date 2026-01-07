"""ChromaDB manager for storing and retrieving context."""
import chromadb
from pathlib import Path
from itertools import chain


class ContextDB:
    def __init__(self, db_path="./data/chroma_db"):
        """Initialize ChromaDB client."""
        self.db_path = db_path
        self.client = chromadb.PersistentClient(path=db_path)
        self.collection = self.client.get_or_create_collection(
            name="user_context",
            metadata={"hnsw:space": "cosine"}
        )

    def ingest_files(self, directory="./data/context_files"):
        """Ingest all text files from directory into ChromaDB."""
        directory = Path(directory)
        if not directory.exists():
            print(f"Directory {directory} does not exist")
            return

        # Clear existing collection and create fresh one
        try:
            self.client.delete_collection("user_context")
        except:
            pass
        self.collection = self.client.create_collection(
            name="user_context",
            metadata={"hnsw:space": "cosine"}
        )

        documents = []
        metadatas = []
        ids = []

        # Support both .txt and .md files
        txt_files = directory.glob("**/*.txt")
        md_files = directory.glob("**/*.md")

        for filepath in chain(txt_files, md_files):
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

            # Split into chunks (simple split by paragraphs)
            chunks = [c.strip() for c in content.split('\n\n') if c.strip()]

            for i, chunk in enumerate(chunks):
                documents.append(chunk)
                metadatas.append({"source": str(filepath), "chunk": i})
                ids.append(f"{filepath.name}_{i}")

        if documents:
            self.collection.add(
                documents=documents,
                metadatas=metadatas,
                ids=ids
            )
            print(f"Ingested {len(documents)} chunks from {directory}")

    def search(self, query, n_results=10):
        """Search for relevant context chunks."""
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        return results['documents'][0] if results['documents'] else []
