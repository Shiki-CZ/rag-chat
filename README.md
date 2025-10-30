# 💬 RAG Chat – Retrieval-Augmented Generation App on Azure

A complete **RAG (Retrieval-Augmented Generation)** chatbot solution built with **FastAPI**, **Streamlit**, and **Azure AI services**.  
The app retrieves relevant context from **Azure AI Search** and generates answers using **Azure OpenAI** models — fully containerized and deployed with **Azure DevOps CI/CD**.

---

## 🚀 Features

- **Full RAG Pipeline**
  - Hybrid vector + keyword retrieval from **Azure AI Search**
  - Contextual response generation via **Azure OpenAI (GPT models)**
  - Conversation and feedback storage in **MongoDB**

- **Frontend**
  - Interactive chat interface built with **Streamlit**
  - User feedback collection and conversation history

- **Backend**
  - FastAPI-based microservice exposing `/ask`, `/feedback`, and `/health`
  - Integration with Azure Cognitive Search & OpenAI APIs
  - Config management via **Azure Key Vault**

- **Azure Integration**
  - Secure secret management (Key Vault + Managed Identity)
  - Observability via **Application Insights**
  - End-to-end **LLM Tracing with Azure AI Foundry**
  - Continuous Deployment from Azure DevOps Pipelines to Azure Web App

---

## 🧠 Architecture

```
 ┌────────────────────────┐
 │      Streamlit UI      │
 │ (Frontend Web App)     │
 └────────────┬───────────┘
              │ REST API
              ▼
 ┌────────────────────────┐
 │ FastAPI Backend (RAG)  │
 │ - Azure Search (Vector)│
 │ - Azure OpenAI (GPT)   │
 │ - MongoDB Logging      │
 └────────────┬───────────┘
              │
     ┌────────┴──────────┐
     │ Azure Services     │
     │ - Key Vault        │
     │ - App Insights     │
     │ - AI Foundry Trace │
     └────────────────────┘
```

---

## 🧩 Technologies Used

**Core:**  
Python, FastAPI, Streamlit, Docker, Azure OpenAI, Azure Cognitive Search, MongoDB  

**Azure Cloud:**  
Azure Key Vault, Azure Container Registry, Azure Web App, Azure DevOps, Application Insights, Azure AI Foundry  

**ML/LLM:**  
RAG (Retrieval-Augmented Generation), GPT-3o, Vector Search, Embeddings  

---

## ⚙️ Local Development

### 1️⃣ Clone and Setup Environment
```bash
git clone https://github.com/Shiki-CZ/rag-chat
cd rag-chat
python -m venv .venv
source .venv/bin/activate   # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### 2️⃣ Run Backend
```bash
cd backend
uvicorn main:app --reload --port 8000
```

### 3️⃣ Run Frontend
```bash
cd frontend
streamlit run app.py --server.port=8501
```

Then open:  
👉 http://127.0.0.1:8501

---

## 🔐 Environment Variables

The app loads secrets from **Azure Key Vault** (if configured) or local `.env` file.

| Variable | Description |
|-----------|--------------|
| `MONGODB_URI` | MongoDB connection string |
| `AZURE_SEARCH_ENDPOINT` | Azure Cognitive Search endpoint |
| `AZURE_SEARCH_KEY` | Azure Cognitive Search key |
| `AZURE_SEARCH_INDEX` | Name of index (e.g., `faqs-index`) |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI resource endpoint |
| `AZURE_OPENAI_KEY` | Azure OpenAI API key |
| `AZURE_OPENAI_DEPLOYMENT` | Chat model deployment (e.g., `o3-mini`) |
| `AZURE_OPENAI_EMB_DEPLOYMENT` | Embedding model deployment |
| `APPLICATIONINSIGHTS_CONNECTION_STRING` | App Insights connection string |
| `AZURE_KEY_VAULT_URI` | Key Vault URI |

---

## 🧰 CI/CD Pipeline

Two pipelines are used:
- **`azure-pipelines-frontend.yml`** – builds Streamlit image, pushes to ACR, deploys to Web App  
- **`azure-pipelines-backend.yml`** – builds FastAPI image, pushes to ACR, deploys to Web App  

Each pipeline triggers automatically on commits to `main` branch within its respective folder.

---

## 🧠 Example Query Flow

1. User asks: “What is Azure Cognitive Search?”  
2. Backend embeds the query → performs vector + keyword search in `faqs-index`  
3. Retrieves top k matching docs and builds context prompt  
4. Sends prompt to Azure OpenAI for completion  
5. Returns final answer to Streamlit UI and logs interaction to MongoDB  


