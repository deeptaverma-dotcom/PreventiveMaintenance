import os
from huggingface_hub import login, create_repo, upload_file

HF_TOKEN = os.getenv("HF_TOKEN")

HF_SPACE_REPO = "DeeptaV/predictive-maintenance-app"

DEPLOYMENT_DIR = "deployment"

if HF_TOKEN:
    login(token=HF_TOKEN)

required_files = [
    "app.py",
    "requirements.txt",
    "Dockerfile",
    "README.md",
    "sample_input.csv"
]

for file in required_files:
    file_path = os.path.join(DEPLOYMENT_DIR,file)

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Missing deployment file: {file_path}")

create_repo(
    repo_id=HF_SPACE_REPO,
    repo_type="space",
    space_sdk="docker",
    exist_ok=True
)

for file in required_files:
    upload_file(
        path_or_fileobj=os.path.join(DEPLOYMENT_DIR,file),
        path_in_repo=file,
        repo_id=HF_SPACE_REPO,
        repo_type="space"
    )

print("="*60)
print("DEPLOYMENT COMPLETED SUCCESSFULLY")
print("="*60)
print("All deployment files uploaded to Hugging Face Space.")
print("Space URL:", f"https://huggingface.co/spaces/{HF_SPACE_REPO}")