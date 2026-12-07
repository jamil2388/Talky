import sys
import os
import time

"""
This script verifies the knowledge retrieval and RAG augmentation:
python verify_knowledge.py "Tell me about penguins"
"""

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from app.services.knowledge_service import KnowledgeService
from app.services.llm_service import LLMService
from app.services.conversation_service import ConversationService
from app.services.stt_service import STTService
from app.services.tts_service import TTSService
from app.services.conversation_manager import ConversationManager
from app.config import GENERATED_AUDIO_DIR

def main():
    query = "Tell me about penguins"
    if len(sys.argv) > 1:
        query = sys.argv[1]

    print(f"Testing Knowledge Retrieval for query: '{query}'")
    knowledge_service = KnowledgeService()
    
    start_time = time.time()
    snippet = knowledge_service.retrieve_knowledge(query)
    retrieval_time = time.time() - start_time
    
    print("\n--- Retrieved Knowledge Snippet ---")
    print(snippet)
    print(f"Retrieval Time: {retrieval_time:.4f} seconds")

    print("\nTesting LLM Prompt Augmentation with Knowledge...")
    llm_service = LLMService()
    prompt = f"Background Knowledge: {snippet}\nUser: {query}\nAI:"
    
    start_time = time.time()
    response = llm_service.generate(prompt)
    llm_time = time.time() - start_time
    
    print("\n--- Augmented LLM Response ---")
    print(response)
    print(f"LLM Generation Time: {llm_time:.4f} seconds")
    print("--------------------------------")

if __name__ == "__main__":
    main()
