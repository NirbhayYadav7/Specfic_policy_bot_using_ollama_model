import os
from pypdf import PdfReader

def read_pdfs(folder):
    text = ""
    for file in os.listdir(folder):
        if file.endswith(".pdf"):
            pdf= PdfReader(os.path.join(folder, file))

            for page in pdf.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted+"\n"
    print("PDF reading completed.")
    return text


##impt = read_pdfs("policies_pdf")
##print(impt)