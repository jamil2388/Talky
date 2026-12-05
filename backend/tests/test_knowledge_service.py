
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

def test_knowledge_service_retrieval():
    '''
    Passing determininstic queries to ensure they retrieve perfectly relevant results

    We need to make sure that -
    For query on topic X, the result contains the phrase X
    For query on topic Y, the result contains the phrase Y
    '''

    query_1 = "Tell me something about penguins"
    query_2 = "Where do lions live?"

    service = KnowledgeService()

    result_1 = service.retrieve_knowledge(query_1)
    result_2 = service.retrieve_knowledge(query_2)

    assert isinstance(result_1, str)
    assert isinstance(result_2, str)

    assert "penguin" in result_1.lower()
    assert "lion" in result_2.lower()







