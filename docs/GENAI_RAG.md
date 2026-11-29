# CivicTrack – Generative AI and RAG Documentation

## 1. Overview

CivicTrack includes an AI-powered citizen assistant that helps users find information about the complaint management system.

The assistant combines Retrieval-Augmented Generation (RAG) with Google's Gemini model.

It uses a local FAQ knowledge base to retrieve relevant information before generating an answer. This helps keep responses connected to CivicTrack-specific information.

## 2. Objectives

The AI assistant aims to:

- Answer common citizen questions.
- Explain complaint submission and tracking.
- Provide information about complaint status and application features.
- Retrieve relevant information from a CivicTrack FAQ knowledge base.
- Generate context-aware answers using Gemini.
- Provide fallback responses when the external AI service is unavailable.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend AI logic |
| FastAPI | AI assistant API |
| Google GenAI SDK | Gemini integration |
| Gemini 3.6 Flash | Language model used by the integration |
| Scikit-learn | TF-IDF vectorization and similarity calculation |
| React | Citizen-facing assistant interface |
| MySQL | Application data storage |

## 4. Project Structure

The main AI assistant files are organized as follows:

```text
backend/
└── app/
    ├── routes/
    │   └── rag_routes.py
    ├── services/
    │   └── rag_service.py
    └── knowledge_base/
        └── civictrack_faq.txt

frontend/
└── src/
    └── pages/
        ├── CivicAssistant.jsx
        └── CivicAssistant.css
```

## 5. Knowledge Base

The local knowledge base is stored in:

`backend/app/knowledge_base/civictrack_faq.txt`

It contains CivicTrack-specific information that the assistant can use when answering citizen questions.

The FAQ knowledge base helps the assistant provide information about supported application features rather than relying entirely on general model knowledge.

## 6. RAG Workflow

Retrieval-Augmented Generation combines information retrieval with language generation.

The CivicTrack assistant follows this general process:

1. The citizen enters a question in the React AI Assistant interface.
2. The frontend sends the question to the FastAPI backend.
3. The backend checks whether a local FAQ answer is available.
4. If retrieval is needed, the service searches the FAQ knowledge base.
5. TF-IDF vectorization represents the question and knowledge-base content numerically.
6. Cosine similarity helps identify relevant information.
7. Retrieved information is supplied as context to Gemini.
8. Gemini generates a response using the retrieved context.
9. The backend returns the response to the frontend.

## 7. RAG Architecture Diagram

```mermaid id="5gq7mn"
flowchart TD
    A[Citizen Question] --> B[React AI Assistant]
    B --> C[FastAPI RAG Endpoint]
    C --> D[Local FAQ Check]
    D -->|Answer Found| E[Local FAQ Response]
    D -->|No Direct Answer| F[Knowledge Base Retrieval]
    F --> G[TF-IDF Vectorization]
    G --> H[Cosine Similarity]
    H --> I[Relevant Context]
    I --> J[Google Gemini]
    J --> K[Generated Answer]
    K --> L[Frontend Response]
    E --> L
    J -->|Unavailable or Error| M[Fallback Handling]
    M --> L
```

## 8. API Integration

The RAG functionality is exposed through a FastAPI endpoint.

**Endpoint:**

```http id="k29jbr"
POST /rag/ask
```

The endpoint requires authentication.

It receives a citizen question and returns an assistant response.

The exact request and response schemas can be inspected in the running FastAPI Swagger documentation.

## 9. Gemini Integration

CivicTrack uses the Google GenAI SDK to communicate with Google's Gemini model.

The Gemini API key is configured through an environment variable rather than being stored directly in source code.

The model is used to generate answers using information retrieved from the local knowledge base.

## 10. Fallback Handling

The assistant includes fallback handling to improve availability.

- If a suitable local FAQ answer is available, it can be returned directly.
- If the Gemini API is unavailable, the service can use local FAQ responses or return an appropriate fallback.
- If relevant information cannot be retrieved, the assistant can indicate that it does not have enough information to answer.

This approach helps reduce unsupported answers and keeps the assistant useful when the external AI service is unavailable.

## 11. Testing and Limitations

The assistant has been tested with questions about supported CivicTrack features, including complaint tracking, staff resolution evidence, administrator capabilities, and attachment size limits.

Questions outside the available knowledge base may receive an insufficient-information response.

The quality of answers depends on:

- The completeness of the FAQ knowledge base.
- The relevance of retrieved information.
- Gemini service availability.
- API quota and rate limits.
- The accuracy of the underlying application documentation.

The assistant should not be treated as a replacement for official complaint records or administrative decisions.

## 12. Future Improvements

Potential improvements include:

- Expanding the FAQ knowledge base.
- Adding more complaint-related question coverage.
- Improving retrieval relevance.
- Adding richer contextual retrieval.
- Monitoring response quality.
- Improving error and quota handling.
- Adding natural-language analytics capabilities.

## 13. Summary

The CivicTrack AI Assistant combines local FAQ retrieval with Gemini-based response generation. Its RAG architecture provides a foundation for context-aware citizen support while maintaining fallback handling when external AI services are unavailable.