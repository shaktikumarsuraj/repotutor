import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_huggingface import HuggingFaceEmbeddings

load_dotenv()

def get_fast_llm():
    """Ultra-cheap model for grading chunks, routing, and verification."""
    return ChatOpenAI(
        model="gpt-5-nano",
        temperature=0,
        max_tokens=512,
    )

def get_reasoning_llm():
    """Low-cost model with strong coding & structured output quality."""
    return ChatOpenAI(
        model="gpt-5-mini",
        temperature=0.2,
        max_tokens=1024,
    )

def get_embeddings():
    """100% local CPU embeddings — zero API cost."""
    return HuggingFaceEmbeddings(
        model_name="BAAI/bge-small-en-v1.5",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )