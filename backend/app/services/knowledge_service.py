import os
from app.config import get_backend_dir
from rank_bm25 import BM25Okapi

class KnowledgeService:
    def __init__(self, knowledge_dir: str = None):
        if knowledge_dir is None:
            knowledge_dir = os.path.join(get_backend_dir(),"knowledge")
        self.knowledge_dir = knowledge_dir

    def load_documents(self) -> dict:
        documents = {}
        if not os.path.exists(self.knowledge_dir):
            return documents

        for i, filename in enumerate(os.listdir(self.knowledge_dir)):
            if filename.endswith(".txt"):
                name_without_extension = os.path.splitext(filename)[0]
                filepath = os.path.join(self.knowledge_dir, filename)

                try:
                    with open(filepath, "r") as f:
                        documents[name_without_extension] = f.read()
                except Exception as e:
                    print(f"Error reading {filename} : {e}")

        return documents


    def chunk_text(self, text: str, chunk_size: int = 20, overlap: int = 10) -> list:
        """
        Splits a large text into smaller, overlapping chunks of words.
        
        Why chunking and overlap?
        - Chunking prevents token overload for local LLMs and improves retrieval precision.
        - Overlap ensures that ideas split across chunk boundaries are fully preserved 
          in adjacent chunks so no context is lost.
        """
        if not text or not text.strip():
            return []

        # Split text into individual words by whitespace
        words = text.split(" ")
        
        # If the text is shorter than or equal to chunk_size, return it as a single chunk
        if len(words) <= chunk_size:
            return [text]

        chunks = []
        
        # Step size determines how far the sliding window moves forward each iteration.
        # e.g., if chunk_size = 100 and overlap = 20, step = 80 words (moving forward by 80 words, 
        # while keeping 20 words from the previous chunk as overlap).
        step = chunk_size - overlap
        
        for i in range(0, len(words), step):
            # Extract the current window of words (Python slice handles index out-of-bounds safely)
            chunk_words = words[i:i + chunk_size]
            chunks.append(" ".join(chunk_words))

            # Stop looping once the window reaches or exceeds the end of the word list
            if i + chunk_size >= len(words):
                break

        return chunks

    def retrieve_knowledge(self, query: str) -> str:
        '''
        Retrieves knowledge from a query.

        Example :
        query : "Tell me about penguins"
        knowledge : "Penguins are arctic mammals ....."

        This function will use bm_25 to retrieve the top_n relevant results from the query
        '''

        documents = self.load_documents() # A dict of the individual docs
        unified_document = " ".join(list(documents.values())) # Joining all the documents as a single string before chunking
        chunked_docs = self.chunk_text(unified_document) # List of chunk strings
        corpus = [doc.lower().split(" ") for doc in chunked_docs] # List of tokenized chunk strings
        tokenized_query = query.lower().split()

        bm25 = BM25Okapi(corpus)
        result = bm25.get_top_n(tokenized_query, corpus, n=1)
        sentence = " ".join(result[0])

        return sentence
