import os
from dotenv import load_dotenv
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchIndex, SimpleField, SearchFieldDataType, SearchableField
)
from azure.core.credentials import AzureKeyCredential

load_dotenv()


endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
key = os.getenv("AZURE_SEARCH_KEY")

index_name = "faqs-index"

client = SearchIndexClient(endpoint=endpoint, credential=AzureKeyCredential(key))

fields = [
    SimpleField(name="id", type=SearchFieldDataType.String, key=True),
    SearchableField(name="question", type=SearchFieldDataType.String, sortable=True),
    SearchableField(name="answer", type=SearchFieldDataType.String)
]

index = SearchIndex(name=index_name, fields=fields)

# pokud index už existuje, smaž a vytvoř znova
try:
    client.delete_index(index_name)
except:
    pass

client.create_index(index)
print(f"Index '{index_name}' created.")
