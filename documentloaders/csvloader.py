from langchain_community.document_loaders import CSVLoader


loader = CSVLoader(file_path='annual-enterprise-survey-2025-financial-year-provisional-size-bands.csv')



docs=loader.lazy_load()




print(docs[0].page_content)