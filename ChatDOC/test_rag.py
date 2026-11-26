from pdf_loader import load_pdf_pages
from text_splitter import split_pages
from embedding import create_embeddings
from faiss_store import create_faiss_index
from rag import ask_question

pages = load_pdf_pages("documents/sample.pdf")

chunks, sources = split_pages(pages)

embeddings = create_embeddings(chunks)

index = create_faiss_index(embeddings)

print("PDF Chatbot Started!")

while True:

    question = input("\nAsk your question (type exit to stop): ")

    if question.lower() == "exit":
        print("Chatbot Closed!")
        break

    answer, selected_sources = ask_question(
        question,
        chunks,
        sources,
        index
    )

    print("\nAnswer:")
    print(answer)

    print("\nSources:")

    for source in selected_sources:
        print(
            source["filename"],
            "- Page:",
            source["page"]
        )