from pdf_loader import load_pdf_pages
from text_splitter import split_pages
from embedding import create_embeddings

pages = load_pdf_pages("documents/sample.pdf")

chunks, sources = split_pages(pages)

embeddings = create_embeddings(chunks)

print("Total Chunks:", len(chunks))
print("Total Embeddings:", len(embeddings))
print("Embedding Dimensions:", len(embeddings[0]))
print("Total Sources:", len(sources))