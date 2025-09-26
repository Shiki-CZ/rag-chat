import os, json
from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential
from dotenv import load_dotenv

load_dotenv()

endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
key = os.getenv("AZURE_SEARCH_KEY")
index_name = "faqs-index"

client = SearchClient(endpoint=endpoint, index_name=index_name, credential=AzureKeyCredential(key))

with open("data/faqs.json", "r") as f:
    docs = json.load(f)

result = client.upload_documents(docs)
print(f"Uploaded {len(result)} documents.")
