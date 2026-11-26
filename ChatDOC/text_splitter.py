from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_pages(pages):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = []
    sources = []

    for page in pages:

        page_chunks = text_splitter.split_text(page["text"])

        for chunk in page_chunks:
            chunks.append(chunk)

            sources.append({
                "filename": page.get("filename", "sample.pdf"),
                "page": page["page"]
            })

    return chunks, sources