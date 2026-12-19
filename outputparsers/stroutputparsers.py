from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

# Initialize Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

# 1st prompt -> Generate a detailed report
template1 = PromptTemplate(
    template="Write a detailed report on {topic}.",
    input_variables=["topic"]
)

# 2nd prompt -> Summarize the report
template2 = PromptTemplate(
    template="Write a 5-line summary of the following text:\n\n{text}",
    input_variables=["text"]
)

# Generate the first prompt
prompt1 = template1.invoke({"topic": "black hole"})

# Get detailed report
result = llm.invoke(prompt1)

print("========== Detailed Report ==========\n")
print(result.content)

# Generate the second prompt
prompt2 = template2.invoke({"text": result.content})

# Get summary
summary = llm.invoke(prompt2)

print("\n========== Summary ==========\n")
print(summary.content)