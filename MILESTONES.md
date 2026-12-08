# Project Milestones

This file is used to track the major development phases, deliverables, and branches for the Local Voice Conversation Assistant. We adhere strictly to Test-Driven Development (TDD), meaning each milestone's implementation is guided and verified by pre-written test suites.

## Phase 1: Backend Base & Mock Services (TDD Core)
- [x] Branch : feature/backend-core
- [x] Write unit and integration tests first for API schemas and basic endpoint structure (`POST /api/conversation/start` and `POST /api/conversation`).
- [x] Set up the FastAPI folder structure, configuration, and dependencies (`requirements.txt`).
- [x] Implement request and response Pydantic schemas in `app/schemas/conversation.py`.
- [x] Create stub endpoint handlers in `app/api/conversation.py` that return mock response data to satisfy pre-written API tests.
- [x] Verify that all base endpoint tests pass successfully.

## Phase 2: Modular AI Services (TDD Service Wrappers)
- [x] Branch : feature/ai-services
- [x] **Speech-to-Text Wrapper (STT):**
  - [x] Write tests to verify STT wrapper behavior using local audio files (success and error conditions).
  - [x] Implement `STTService` class using a local STT engine (e.g., HuggingFace Transformers, Whisper-cpp, or Faster-Whisper).
  - [x] Run STT tests and ensure the service successfully transcribes standard test audio files.
- [x] **Language Model Wrapper (LLM):**
  - [x] Write tests to verify LLM response restrictions (simple English, max one sentence, child-friendly).
  - [x] Implement `LLMService` class with a local LLM runner integration and custom system prompts.
  - [x] Run LLM tests and verify prompt constraints are strictly satisfied.
- [x] **Text-to-Speech Wrapper (TTS):**
  - [x] Write tests to verify audio file generation, file output pathing, and metadata completeness.
  - [x] Implement `TTSService` class using a local TTS engine (e.g., pyttsx3, gTTS offline, Coqui TTS, or equivalent).
  - [x] Run TTS tests and ensure playable audio files are compiled correctly offline.
- [x] **Conversation Context Manager:**
  - [x] Write unit tests to verify context truncation (ensuring history stays within 3 to 6 turns) and role alternation.
  - [x] Implement `ConversationManager` class maintaining state/history limits.
  - [x] Run context manager tests and ensure correct context assembly.

## Phase 3: Connected Backend Pipeline Integration
- [x] Branch : feature/backend-integration
- [x] Write comprehensive integration tests for the full pipeline (`Audio file input -> STT -> History Context -> LLM -> TTS -> Audio output response`).
- [x] Refactor `ConversationService` in `app/services/conversation_service.py` to orchestrate actual service instances.
- [x] **Update endpoints in `app/api/conversation.py` to route real requests through the complete orchestration pipeline.**
- [x] **Verify the full pipeline's functional success using integration tests offline.**

## Phase 4: Frontend Development & Component Testing
- [x] Branch : feature/frontend-ui
- [x] Initialize the React project with Vite, setup test suites (Jest/React Testing Library) and write basic component unit tests.
- [x] Develop and test `AudioRecorder.jsx` for recording voice from browser microphone and handling state.
- [x] Implement API helper in `api.js` to send recorded audio blobs and receive JSON/Audio outputs.
- [x] Develop and test `Conversation.jsx` for displaying history logs and initiating conversations.
- [x] Assemble all frontend parts in `App.jsx`, running local component/integration tests to ensure correct frontend flow with live backend.

## Phase 5: Real Local AI Services Integration
- [x] Branch : feature/real-ai-services
- [x] Implement robust local STT service (e.g., faster-whisper) with proper audio preprocessing and transcription.
- [x] Integrate local LLM runner (e.g., Ollama or lightweight transformers/llama-cpp) with strict prompt constraints (simple English, single sentence).
- [x] Configure local TTS service to output clean speech audio and support static file serving via FastAPI.
- [x] Verify full end-to-end backend integration pipeline with real local models via integration tests.

## Phase 6: Refinement, Latency & Final Verification
- [x] Branch : feature/refinement-optimization
- [x] Keep up to N recorded and generated audio files
- [x] Create a central config file for the parameters for backend and frontend
- [ ] Add latency instrumentation tests to benchmark local pipeline execution.
- [ ] Refine local model configurations and quantization to optimize execution speed on standard hardware.
- [ ] Perform prompt engineering to make suitable output to continue conversation.
- [x] Humanize the voice of the TTS
- [x] Plan another phase for adding knowledge base for the LLM
- [ ] Dockerize the project (1 failed attempt at commit 1101970) 
- [ ] Perform full-pipeline manual and automated testing to ensure offline reliability and child-appropriate conversation guidelines.

## Phase 7: Local Knowledge Base (RAG) Integration for LLM
- [x] Branch : `feature/knowledge-base`
- [x] **7.1: Document Storage & Lightweight Chunking Service (TDD)**
  - [x] Write unit tests for loading, parsing, and chunking local source documents into 100-200 word segments (with 20-word overlap) stored in `backend/knowledge/`.
  - [x] Implement `KnowledgeService` in `backend/app/services/knowledge_service.py` to manage efficient document parsing and chunk indexing.
- [x] **7.2: CPU-Optimized Lexical Retrieval Mechanism (TDD)**
  - [x] Write tests for relevance retrieval using fast lexical search (e.g., BM25 via `rank-bm25`) to ensure zero heavy embedding overhead and high CPU efficiency.
  - [x] Implement the retrieval module to fetch top-1 or top-2 relevant knowledge chunks for a given user query.
- [x] **7.3: LLM Context Augmentation & Prompt Integration (TDD)**
  - [x] Write integration tests verifying that retrieved knowledge snippets are concisely injected into the LLM prompt without expanding context excessively.
  - [x] Update `LLMService` and `ConversationService` to blend retrieved context while strictly enforcing child-friendly, single-sentence response constraints.
- [x] **7.4: Verification & End-to-End Testing**
  - [x] Create verification scripts (`verify_knowledge.py`) and update backend integration tests (`test_integration.py`).
  - [ ] Perform full pipeline validation ensuring offline speed, low memory usage, and accurate fact retrieval.
