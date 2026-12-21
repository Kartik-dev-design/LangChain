from langchain_community.document_loaders import WebBaseLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
)

prompt=PromptTemplate(
    template='Write a summary for the following product review - \n {review}',
    input_variables=['review']
)

url='https://www.amazon.in/realme-7000mAh-Battery-Display-Octa-core/dp/B0GTRHJYYF/ref=sr_1_1_sspa?_encoding=UTF8&content-id=amzn1.sym.042d46f5-694e-468c-9cb3-67fb658627a2&dib=eyJ2IjoiMSJ9.HxVsYWH23gB4XB49SlWpTahSD_nn2aNRnS3ZjTsx2Xqn5MNx_FA4Dj73ktDT4EWkVUb48KGKWR5TehKvRQu8b-L0mFs0wVMy_jfqGPPMgeuKNufBUpLcMkBmVb6qYb_xwbN_lrUzZbikLkzgN__d9BnG5TnmPIN0R0VLLxnjJi_JuEqfL1_GvUYXvajA_a2rlUXvKdvspfFrSj825lLabm6rFbX_eSy0Amec0ndYRXMXRejv2U70GpjonFiw1jFb_T0jS_iWzH6CkpphGbExzyWOx0TfNFi5j4M4kIUtp0E.WGx_Vf0XKqQOO2m2qfsa_Ls1DhOFDn6ueYCZKygR9oU&dib_tag=se&pd_rd_r=8a0d9418-7ec2-42fa-884d-775ad81600f1&pd_rd_w=HAjFY&pd_rd_wg=SAUMi&qid=1786270417&refinements=p_36%3A1550000-2590000&rnid=1318502031&s=electronics&sr=1-1-spons&aref=IaJ7eOKGLj&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGZfYnJvd3Nl&th=1'


loader = WebBaseLoader(url)

docs = loader.load()

parser = StrOutputParser()

chain = prompt | model | parser


# print(len(docs))

result = chain.invoke({'review':docs[0].page_content})

print(result)


# print(docs[0].page_content)