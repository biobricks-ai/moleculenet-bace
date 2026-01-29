import requests
import os

url = "http://deepchem.io.s3-website-us-west-1.amazonaws.com/datasets/bace.csv"
output_path = "download/bace.csv"

response = requests.get(url)
response.raise_for_status()

with open(output_path, "wb") as f:
    f.write(response.content)

print(f"Downloaded {url} to {output_path}")
