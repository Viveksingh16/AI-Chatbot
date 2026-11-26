import pytesseract
from pdf2image import convert_from_path
from pypdf import PdfReader

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

POPPLER_PATH = r"C:\Users\Vivek singh\Downloads\Release-26.09.0-0\poppler-26.09.0\Library\bin"


def load_pdf_pages(file_path):
    reader = PdfReader(file_path)

    print("Total Pages:", len(reader.pages))

    pages = []

    for page_number, page in enumerate(reader.pages):
        page_text = page.extract_text() or ""

        if not page_text.strip():
            print("Using OCR for page:", page_number + 1)

            images = convert_from_path(
                file_path,
                first_page=page_number + 1,
                last_page=page_number + 1,
                poppler_path=POPPLER_PATH
            )

            page_text = pytesseract.image_to_string(images[0])

        pages.append({
            "page": page_number + 1,
            "text": page_text
        })

    return pages


def load_pdf(file_path):
    pages = load_pdf_pages(file_path)
    return "\n".join(page["text"] for page in pages)


if __name__ == "__main__":
    print("PDF Loading Started")

    pdf_pages = load_pdf_pages("documents/sample.pdf")

    for page in pdf_pages:
        print("\nPage:", page["page"])
        print(page["text"])

    print("\nPDF Loading Completed")