from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from  langchain_core.output_parsers import StrOutputParser
load_dotenv()


llm=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"    
)


prompt1=PromptTemplate(
       template="Generate a detailed report on the {topic} ",
       input_variables=['topic'],
)


prompt2=PromptTemplate(
       template="Generate a 5 esseintial points of the detailed report on the {text} ",
       input_variables=['text'],
)

parser=StrOutputParser()

chain=prompt1 | llm | parser | prompt2 | llm | parser 

result=chain.invoke({'topic':'unemployement'})

print(result)

