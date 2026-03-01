import pdfplumber

def extract_text(pdf_path):
    text=""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text()+" "
    return text.strip()

# if __name__ == "__main__":
#     pdf_path = "bala.pdf"  # change this to your PDF name
#     extracted_text = extract_text(pdf_path)
#     print("\n----- Extracted Text -----\n")
#     print(extracted_text)