from langchain_community.document_loaders import PyPDFLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash")
loader = PyPDFLoader('Dsa.pdf')

loaded_docs = loader.load()

print(loaded_docs[0].page_content)

print(loaded_docs[0].metadata)