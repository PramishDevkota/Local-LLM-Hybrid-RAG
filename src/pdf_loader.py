
import pymupdf


def extract_pdf(pdf_path):

    documents = []

    pdf = pymupdf.open(pdf_path)

    for page_number, page in enumerate(pdf):

        text = page.get_text("text")

        if text.strip():

            documents.append({
                "text": text,
                "metadata": {
                    "source": pdf_path,
                    "page": page_number + 1,
                    "total_pages": len(pdf)
                }
            })

    pdf.close()

    return documents
