import kagglehub

# Download latest version
path = kagglehub.dataset_download("varpit94/tesla-stock-data-updated-till-28jun2021")

print("Path to dataset files:", path)