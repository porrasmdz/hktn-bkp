from __future__ import annotations
from typing import Dict, Any, Iterable, List, Optional
import hashlib

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter

from app.config import settings
from app.ontology import infer_section, DEFAULT_ONTOLOGY


def _hash_id(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:16]


def get_vs() -> Chroma:
    embeddings = OpenAIEmbeddings(model=settings.EMBEDDING_MODEL, api_key=settings.OPENAI_API_KEY)
    vs = Chroma(
        collection_name=settings.CHROMA_COLLECTION,
        embedding_function=embeddings,
        persist_directory=settings.CHROMA_PERSIST_DIR,
    )
    return vs


def ingest_text(
    vs: Chroma,
    text: str,
    meta_base: Dict[str, Any],
    chunk_size: int = 1200,
    overlap: int = 180,
    ontology: Dict[str, Any] = DEFAULT_ONTOLOGY,
) -> str:
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=overlap)
    chunks = splitter.split_text(text)
    doc_id = meta_base.get("doc_id") or _hash_id(text)  # stable-ish id
    add_texts: List[str] = []
    metadatas: List[Dict[str, Any]] = []

    for i, c in enumerate(chunks):
        section = infer_section(c, ontology)
        meta = {**meta_base, "chunk": i, "section": section}
        add_texts.append(c)
        metadatas.append(meta)

    ids = [f"{doc_id}-{i:05d}" for i in range(len(add_texts))]
    vs.add_texts(add_texts, metadatas=metadatas, ids=ids)
    vs.persist()
    return doc_id


def retriever_for_doc(vs: Chroma, doc_id: str, k: int = 6, section: Optional[str] = None):
    where = {"doc_id": doc_id}
    if section:
        where["section"] = section
    return vs.as_retriever(search_kwargs={"k": k, "filter": where})


def retriever_for_standard(vs: Chroma, version: Optional[str] = None, k: int = 6):
    where = {"tipo": "standard"}
    if version:
        where["version"] = version
    return vs.as_retriever(search_kwargs={"k": k, "filter": where})
