import requests
import time
from pypdf import PdfReader
from dotenv import load_dotenv
import os
load_dotenv()

# Define the text and voice characteristics
reader=PdfReader('twinkel.pdf')
num_pages=len(reader.pages)
text=""
for i in range(num_pages):
    page=reader.pages[i]
    page_text=page.extract_text()
    text+=page_text

text=text[:500]
# Set up your API credentials
headers = {
    "x-api-key":os.getenv("API_KEY"),  # Replace with your actual API key
    "Content-Type": "application/json"
}

data={
    "text":text,
    "voice_id":20299,
    "language":1,
    "age":35,
    "gender":1,
}

resp=requests.get("https://client.camb.ai/apis/list-voices",headers=headers)
print(resp.json())

response=requests.post("https://client.camb.ai/apis/tts",headers=headers,json=data)
response.raise_for_status()
task_id=response.json()["task_id"]


while True:
    status_response=requests.get(f"https://client.camb.ai/apis/tts/{task_id}",headers=headers)
    status_response.raise_for_status()
    status=status_response.json()['status']
    print(status)

    if status=="SUCCESS":
        run_id=status_response.json()["run_id"]
        print(run_id)
        break
    time.sleep(2)



params={
    "output_type":"file_url"
}
result_resp=requests.get(
    f"https://client.camb.ai/apis/tts-result/{run_id}",headers=headers,params=params
)
result_resp.raise_for_status()
result_data=result_resp.json()
print(result_data)
print(f"Your Audiobook:{result_data['output_url']}")