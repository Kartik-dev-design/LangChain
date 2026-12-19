from langchain_google_genai import ChatGoogleGenerativeAI
from typing import TypedDict, Annotated
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()
llm=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)
template1 = PromptTemplate(
    template="Write a detailed report on {topic}.",
    input_variables=["topic"]
)
# 2nd prompt -> Summarize the report
template2 = PromptTemplate(
    template="Write a 5-line summary of the following text:\n\n{text}",
    input_variables=["text"]
)
parsers=StrOutputParser()
chain=template1 | llm | parsers | template2 | llm | parsers
result=chain.invoke({"topic":"black hole"})
print(result)
