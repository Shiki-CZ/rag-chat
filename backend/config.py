# backend/config.py
import os
from functools import lru_cache
from azure.identity import DefaultAzureCredential, AzureCliCredential
from azure.keyvault.secrets import SecretClient

KV_ENV = "AZURE_KEY_VAULT_URI"

def _credential():
    # Lokálně preferuj Azure CLI, v Azure použij Managed Identity (DefaultAzureCredential)
    if os.getenv("RUNNING_IN_PRODUCTION") == "1":
        return DefaultAzureCredential()
    try:
        return AzureCliCredential()
    except Exception:
        return DefaultAzureCredential()

@lru_cache(maxsize=1)
def get_secret_client() -> SecretClient:
    kv_uri = os.getenv(KV_ENV)
    if not kv_uri:
        raise RuntimeError(f"{KV_ENV} not set")
    return SecretClient(vault_url=kv_uri, credential=_credential())

def get_secret(name: str) -> str:
    return get_secret_client().get_secret(name).value

@lru_cache(maxsize=1)
def settings():
    return {
        # Mongo
        "MONGODB_URI": get_secret("MONGODB-URI"),
        "MONGODB_DB":  get_secret("MONGODB-DB"),
        "MONGODB_COLLECTION": get_secret("MONGODB-COLLECTION"),

        # Azure AI Search
        "SEARCH_ENDPOINT": get_secret("AZURE-SEARCH-ENDPOINT"),  # https://<name>.search.windows.net
        "SEARCH_KEY":      get_secret("AZURE-SEARCH-KEY"),
        "SEARCH_INDEX":    get_secret("AZURE_SEARCH_INDEX"),     # např. "docs"

        # Azure OpenAI
        "AOAI_ENDPOINT":   get_secret("AZURE-OPENAI-ENDPOINT"),  # https://<name>.openai.azure.com/
        "AOAI_API_KEY":    get_secret("AZURE-OPENAI-KEY"),
        "AOAI_CHAT_DEPLOY":get_secret("AZURE-OPENAI-DEPLOYMENT"),   # např. gpt-4o-mini
        "AOAI_EMB_DEPLOY": get_secret("AZURE-OPENAI-EMB-DEPLOYMENT"),    # např. text-embedding-3-large
    }