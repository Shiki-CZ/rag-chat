import os
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient
from dotenv import load_dotenv

load_dotenv()

class Config:
    def __init__(self):
        self.keyvault_url = os.getenv("AZURE_KEY_VAULT_URI")

        if not self.keyvault_url:
            raise ValueError("❌ AZURE_KEY_VAULT_URI not found")

        # Managed Identity nebo lokální credentials
        self.credential = DefaultAzureCredential()
        self.client = SecretClient(vault_url=self.keyvault_url, credential=self.credential)

    def get_secret(self, name: str):
        return self.client.get_secret(name).value
