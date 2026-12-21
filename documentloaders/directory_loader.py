from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path='../books',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)


docs=loader.lazy_load()
#yaha par maine directory loader ka use karke '../books' directory me jitne bhi pdf files hain unko load kar liya using directory loader



for document in docs:
    print(document.metadata)
#abb kyuki har ek page document ban chuka hain toh maine har ek document ka metadata print kar liya using for loop 
#abb yeh bahut hi time taking process hain issliye maine abb lazy loder ka use kar lunga
#jisse maine jitne bhi pdf files hain unko load kar liya using directory loader and then har ek document ka metadata print kar liya using for loop
#lazy loade mujhe ek genetor lake de deta hain 
