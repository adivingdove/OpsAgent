import os
from langchain_google_genai import ChatGoogleGenerativeAI

def setup_proxy(proxy):
    for k in ["HTTP_PROXY","HTTPS_PROXY","http_proxy","https_proxy"]:
        os.environ[k] = proxy
    os.environ["NO_PROXY"] = "localhost,127.0.0.1"
    os.environ["GOOGLE_API_USE_GRPC"] = "false"

setup_proxy("http://127.0.0.1:7890")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key="AIzaSyCkt9ruy21F0VgzQ8BUGkfyUkEAdyQq57M",
)
result = llm.invoke("who are you?")
print(result.content)