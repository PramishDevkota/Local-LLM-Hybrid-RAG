
from src.pdf_loader import extract_pdf
import os

pdf_path = "data/uploads/simple.pdf"

if not os.path.exists(pdf_path):
    print("PDF file not found!")
    exit()

documents = extract_pdf(pdf_path)

print("\nPDF EXTRACTION")

print(f"Total pages extracted: {len(documents)}")

for document in documents:

    print("\n-----------------------------------")

    print(f"Metadata: {document['metadata']}")

    print("\nExtracted Text:")

    print(document["text"])

print("\nEXTRACTION COMPLETED")
