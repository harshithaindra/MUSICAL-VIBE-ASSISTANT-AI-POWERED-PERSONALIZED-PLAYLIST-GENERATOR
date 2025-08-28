# rag_helper.py

from __future__ import annotations
import os
from typing import List, Optional

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import CharacterTextSplitter


# Default files to index (adjust or pass your own list to build_vector_db)
DEFAULT_SONG_FILES = [
    "songs.txt",
    "songs_tamil.txt",
    "songs_hindi.txt",
    "songs_telugu.txt",
    "songs_malayalam.txt",
]


def _infer_language_from_filename(path: str) -> str:
    """Infer language label from filename; falls back to 'english/unspecified'."""
    name = os.path.basename(path).lower()
    if "tamil" in name:
        return "tamil"
    if "hindi" in name:
        return "hindi"
    if "telugu" in name:
        return "telugu"
    if "malayalam" in name:
        return "malayalam"
    # You can refine this logic if you add more languages
    return "english/unspecified"


def build_vector_db(
    song_files: Optional[List[str]] = None,
    persist_dir: str = "chroma_store",
    collection_name: str = "songs",
) -> Chroma:
    """
    Build a Chroma vector DB from one or multiple song text files.
    - Splits documents into chunks
    - Uses 'sentence-transformers/all-MiniLM-L6-v2' embeddings
    - Persists to `persist_dir` so it can be re-used later
    """
    song_files = song_files or DEFAULT_SONG_FILES

    # Load all existing files
    documents = []
    files_found = 0
    for file_path in song_files:
        if os.path.exists(file_path):
            files_found += 1
            loader = TextLoader(file_path, encoding="utf-8")
            docs = loader.load()  # List[Document]
            # Tag language based on file name
            language = _infer_language_from_filename(file_path)
            for d in docs:
                d.metadata = d.metadata or {}
                d.metadata["language"] = language
                d.metadata["source"] = file_path
            documents.extend(docs)
        else:
            print(f"⚠️  Skipping {file_path} (file not found).")

    if not documents:
        raise FileNotFoundError(
            "No song documents found. Please ensure your song files exist in the working directory."
        )

    # Split into chunks for better retrieval
    splitter = CharacterTextSplitter(chunk_size=300, chunk_overlap=50)
    chunks = splitter.split_documents(documents)

    # Create embeddings
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    # Build & persist vector DB (note: use `embedding=` when building)
    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=persist_dir,
        collection_name=collection_name,
    )

    print(
        f"✅ Vector DB built with {len(chunks)} chunks "
        f"from {files_found} file(s) and stored in '{persist_dir}' (collection='{collection_name}')."
    )
    return vectordb


def get_relevant_songs(
    query: str,
    persist_dir: str = "chroma_store",
    collection_name: str = "songs",
    k: int = 5,
) -> List[str]:
    """
    Query the persisted vector DB and return top-k matching chunks as strings.
    """
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    # Re-open existing DB (note: use `embedding_function=` when reading)
    vectordb = Chroma(
        persist_directory=persist_dir,
        collection_name=collection_name,
        embedding_function=embeddings,
    )

    results = vectordb.similarity_search(query, k=k)
    return [r.page_content for r in results]


def query_by_mood_language(
    mood: str,
    language: Optional[str] = None,
    persist_dir: str = "chroma_store",
    collection_name: str = "songs",
    k: int = 5,
) -> List[str]:
    """
    Convenience helper: build a natural query from mood + (optional) language.
    Examples:
      - query_by_mood_language("happy", "tamil")
      - query_by_mood_language("energetic", "hindi")
      - query_by_mood_language("sad")
    """
    if language:
        query = f"I feel {mood}. Suggest {language} songs that match this mood."
    else:
        query = f"I feel {mood}. Suggest songs that match this mood."
    return get_relevant_songs(query, persist_dir=persist_dir, collection_name=collection_name, k=k)


if __name__ == "__main__":
    # Quick manual build & smoke test
    build_vector_db()
    sample = query_by_mood_language("happy", "tamil", k=3)
    print("\n🔎 Sample results (happy, tamil):\n")
    for i, s in enumerate(sample, 1):
        print(f"{i}. {s}\n")
