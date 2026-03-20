import os
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient
from openai import AsyncAzureOpenAI
from dotenv import load_dotenv

# Load local environment variables
load_dotenv()

def get_secure_openai_client():
    """
    Fetches the API key from Azure Key Vault and returns an async OpenAI client.
    """
    # --- HACKATHON LOCAL OVERRIDE ---
    USE_KEY_VAULT = False 
    
    key_vault_name = os.getenv("KEY_VAULT_NAME") 
    
    if USE_KEY_VAULT and key_vault_name:
        vault_url = f"https://{key_vault_name}.vault.azure.net/"
        credential = DefaultAzureCredential()
        secret_client = SecretClient(vault_url=vault_url, credential=credential)
        
        # Pull the key directly from Azure Key Vault
        api_key = secret_client.get_secret("AZURE-OPENAI-API-KEY").value
        endpoint = secret_client.get_secret("AZURE-OPENAI-ENDPOINT").value
    else:
        # Fallback for local testing
        api_key = os.getenv("AZURE_OPENAI_API_KEY")
        endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")

    if not api_key or not endpoint:
        raise ValueError("Missing Azure OpenAI Keys! Please check your .env file.")

    # Initialize the official Azure OpenAI Client
    client = AsyncAzureOpenAI(
        api_key=api_key,
        api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview"),
        azure_endpoint=endpoint
    )
    
    return client