from langchain_google_genai import ChatGoogleGenerativeAI
from typing import  TypedDict,Annotated
from dotenv import load_dotenv
load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)
#Schema banaya j0ooh bata raha hain ki mujhe llm sae output kaisa chahaiyae 
#joki help karega structured iuput lana maein toh isske 3 method hain jismee
#pehla hain typed dictionary
class Review(TypedDict):
    key_themes:Annotated[list[str],"List of key themes in the review"]
    summary:Annotated[str,"A brief summary of the review"]
    sentiment:Annotated[str,"Return sentiment of the review either negative,positive or neutral"]
    pros:Annotated[list[str],"List of pros mentioned in the review"]
    cons:Annotated[list[str],"List of cons mentioned in the review"]

structuredmodel=llm.with_structured_output(Review)

result = structuredmodel.invoke("""I recently upgraded to the Samsung Galaxy S24 Ultra, and I must say, it’s an absolute powerhouse! The Snapdragon 8 Gen 3 processor makes everything lightning fast—whether I’m gaming, multitasking, or editing photos. The 5000mAh battery easily lasts a full day even with heavy use, and the 45W fast charging is a lifesaver.
The S-Pen integration is a great touch for note-taking and quick sketches, though I don't use it often. What really blew me away is the 200MP camera—the night mode is stunning, capturing crisp, vibrant images even in low light. Zooming up to 100x actually works well for distant objects, but anything beyond 30x loses quality.

However, the weight and size make it a bit uncomfortable for one-handed use. Also, Samsung’s One UI still comes with bloatware—why do I need five different Samsung apps for things Google already provides? The $1,300 price tag is also a hard pill to swallow.

Pros:
Insanely powerful processor (great for gaming and productivity)
Stunning 200MP camera with incredible zoom capabilities
Long battery life with fast charging
S-Pen support is unique and useful
                                 
Review by Kartik Singh
""")

print(result['summary'])