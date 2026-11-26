from pdf_loader import load_pdf_pages
from text_splitter import split_pages

pages = load_pdf_pages("documents/sample.pdf")

chunks, sources = split_pages(pages)

print("Total Chunks:", len(chunks))
print("Total Sources:", len(sources))

for i, chunk in enumerate(chunks):
    print("\nChunk:", i + 1)
    print("Source:", sources[i])
    print(chunk)