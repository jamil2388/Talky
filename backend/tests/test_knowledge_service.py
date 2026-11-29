
import pytest
from app.services.knowledge_service import KnowledgeService

def test_knowledge_service_loads_documents():
    service = KnowledgeService()
    documents = service.load_documents()

    # Verify we successfully load the docs as dict or list
    assert isinstance(documents, dict)
    assert len(documents) > 5 # We created 5-6 texts so far, more to come
    assert "animals" in documents or any("animals" in k.lower() for k in documents.keys())

def test_knowledge_service_chunking():
    service = KnowledgeService()

    # Create a test string with 250 words
    sample_text = " ".join(f"word{i}" for i in range(250))

    # Create chunks from the text
    chunks = service.chunk_text(sample_text, chunk_size=100, overlap = 20)

    assert len(chunks) > 1 # Chunks were actually created
    assert len(chunks[0].split()) <= 100 # Chunks of not more than 100 words

    overlap_words_in_chunk0 = chunks[0].split()[-20:] # Last 20 words in regular order
    overlap_words_in_chunk1 = chunks[1].split()[:20]

    assert overlap_words_in_chunk0 == overlap_words_in_chunk1

