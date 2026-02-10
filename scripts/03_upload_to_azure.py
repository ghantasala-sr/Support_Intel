from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv
import os

load_dotenv()

connection_string = os.environ['AZURE_STORAGE_CONNECTION_STRING']
blob_service = BlobServiceClient.from_connection_string(connection_string)
container = blob_service.get_container_client('datalake')

files = {
    'data/tickets.csv': 'raw/tickets/tickets.csv',
    'data/customers.csv': 'raw/customers/customers.csv',
    'data/agents.csv': 'raw/agents/agents.csv',
    'data/products.csv': 'raw/products/products.csv',
    'data/sla_policies.csv': 'raw/sla_policies/sla_policies.csv'
}

print("Uploading to Azure Blob Storage...\n")

for local_path, blob_path in files.items():
    file_size = os.path.getsize(local_path) / 1024
    print(f"Uploading {local_path} ({file_size:.1f} KB)")
    print(f"  → {blob_path}")
    
    with open(local_path, 'rb') as f:
        container.upload_blob(name=blob_path, data=f, overwrite=True)
    print(f"  ✓ Done\n")

print("✅ All files uploaded!")