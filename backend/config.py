import os
from functools import lru_cache
from azure.identity import DefaultAzureCredential, AzureCliCredential
from azure.keyvault.secrets import SecretClient
from dotenv import load_dotenv

load_dotenv()  # načte .env při lokálním vývoji

def get_secret_client():
    kv_uri = os.getenv("AZURE_KEY_VAULT_URI")
    if not kv_uri:
        raise ValueError("Missing AZURE_KEY_VAULT_URI environment variable")

    credential = DefaultAzureCredential(exclude_cli_credential=True)
    return SecretClient(vault_url=kv_uri, credential=credential)

def get_secret(name: str):
    try:
        return get_secret_client().get_secret(name).value
    except Exception as e:
        # fallback pro lokální vývoj
        print(f"[WARN] Could not fetch {name} from Key Vault ({e}), using .env value instead.")
    return os.getenv(name)

def settings():
    return {
        # Mongo
        "MONGODB_URI": get_secret("MONGODB-URI"),
        "MONGODB_DB":  get_secret("MONGODB-DB"),
        "MONGODB_COLLECTION": get_secret("MONGODB-COLLECTION"),

        # Azure AI Search
        "SEARCH_ENDPOINT": get_secret("AZURE-SEARCH-ENDPOINT"),  # https://<name>.search.windows.net
        "SEARCH_KEY":      get_secret("AZURE-SEARCH-KEY"),
        "SEARCH_INDEX":    get_secret("AZURE-SEARCH-INDEX"),

        # Azure OpenAI
        "AOAI_ENDPOINT":   get_secret("AZURE-OPENAI-ENDPOINT"),  # https://<name>.openai.azure.com/
        "AOAI_API_KEY":    get_secret("AZURE-OPENAI-KEY"),
        "AOAI_CHAT_DEPLOY":get_secret("AZURE-OPENAI-DEPLOYMENT"),   # např. gpt-4o-mini
        "AOAI_EMB_DEPLOY": get_secret("AZURE-OPENAI-EMB-DEPLOYMENT"),    # např. text-embedding-3-large
    }