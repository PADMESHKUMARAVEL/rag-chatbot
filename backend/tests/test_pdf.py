from app.services.pdf_loader import load_and_split_pdf

chunks = load_and_split_pdf(r"C:\Users\ELCOT\Documents\clgdocuments\surveysparrow\PADMESH K_CSE_2303717610421037.pdf")  # Replace with your PDF path

print(f"Number of chunks: {len(chunks)}")

print("\nFirst chunk:\n")
print(chunks[0].page_content)

print("\nMetadata:")
print(chunks[0].metadata)