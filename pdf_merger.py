import os
from pypdf import PdfWriter
merger = PdfWriter()
for i in os.listdir("sample"):
    if i.endswith(".pdf"):
        merger.append(f"sample/{i}")

merger.write("merged_pdf.pdf")
merger.close()