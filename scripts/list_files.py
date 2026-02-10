from huggingface_hub import list_repo_files

files = list_repo_files("Tobi-Bueck/customer-support-tickets", repo_type="dataset")
for f in files:
    print(f)