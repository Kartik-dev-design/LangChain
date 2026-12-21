from langchain_community.document_loaders import TextLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash") 
# yaha par maine  model invoke kar liya
prompt = PromptTemplate(
    template='Write a summary for the following poem - \n {poem}',
    input_variables=['poem']
)
# yaha par maine prompt template create kar liya jisme input variable 'poem' hai aur template me summary likhne ke liye instruction diya hai
parser = StrOutputParser()
# yaha par maine output parser create kar liya
loader = TextLoader('cricket.txt', encoding='utf-8')
# encoding='utf-8' ka use karke maine 'cricket.txt' file ko load kiya aur 
# text recover karne ke liye encoding ka use kiya
#from bytes to charecters
docs = loader.load() 
# yaha par maine text loader ka use karke 'cricket.txt' file ko load kiya aur docs variable me store kar liya
print(type(docs))
print(len(docs))
print(docs[0].page_content)
print(docs[0].metadata)
chain = prompt | model | parser
print(chain.invoke({'poem':docs[0].page_content}))