from pdf_loader import load_pdf_pages
from text_splitter import split_pages
from embedding import create_embeddings
from faiss_store import create_faiss_index

pages = load_pdf_pages("documents/sample.pdf")

chunks, sources = split_pages(pages)

embeddings = create_embeddings(chunks)

index = create_faiss_index(embeddings)

print("FAISS Index Created Successfully!")
print("Total Vectors Stored:", index.ntotal)

