from langchain_google_genai import GoogleGenerativeAIEmbeddings

from dotenv import load_dotenv
load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(
   model="models/gemini-embedding-001",
 dimension=1024 )

documents=["My name is Kartik","I am from India","I love programming in Python",
           "I am learning LangChain","LangChain is a great framework for building LLM applications"]
vectors=embeddings.embed_documents(documents)
print((vectors))