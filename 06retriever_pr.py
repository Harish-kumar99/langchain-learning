from langchain_community.document_loaders import TextLoader
from langchain_community.retrievers import BM25Retriever
from langchain_core.documents import Document

# Load document
docs = TextLoader("FAQ.txt").load()

# Split document into smaller chunks
chunks = [
    Document(page_content=text)
    for text in docs[0].page_content.split("\n\n")
    if text.strip()
]

# Create BM25 retriever
retriever = BM25Retriever.from_documents(chunks, k=2)

# Search relevant content
res = retriever.invoke(
    "what is fee"
)

print(res[0].page_content)