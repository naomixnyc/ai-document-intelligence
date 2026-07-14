import io
import PyPDF2
import docx

def parse_txt(file_bytes) -> str:
    """
    Parses a plain text file from bytes.
    Tries decoding with UTF-8 first, falls back to ISO-8859-1 (Latin-1).
    """
    if not file_bytes:
        raise ValueError("The uploaded text file is empty.")
    
    try:
        return file_bytes.decode("utf-8")
    except UnicodeDecodeError:
        try:
            return file_bytes.decode("latin-1")
        except Exception as e:
            raise ValueError(f"Failed to decode text file. Supported encodings: UTF-8, Latin-1. Error: {str(e)}")

def parse_docx(file_bytes) -> str:
    """
    Parses a Word document (.docx) from bytes using python-docx.
    """
    if not file_bytes:
        raise ValueError("The uploaded DOCX file is empty.")
    
    try:
        doc_io = io.BytesIO(file_bytes)
        doc = docx.Document(doc_io)
        
        full_text = []
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                full_text.append(paragraph.text)
                
        # Also extract from tables if present
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    if cell.text.strip():
                        full_text.append(cell.text.strip())
                        
        if not full_text:
            raise ValueError("No readable text found in the DOCX document.")
            
        return "\n\n".join(full_text)
    except Exception as e:
        if isinstance(e, ValueError):
            raise e
        raise ValueError(f"Failed to parse DOCX file. Ensure it is a valid, uncorrupted .docx file. Error: {str(e)}")

def parse_pdf(file_bytes) -> str:
    """
    Parses a PDF document (.pdf) from bytes using PyPDF2.
    """
    if not file_bytes:
        raise ValueError("The uploaded PDF file is empty.")
        
    try:
        pdf_io = io.BytesIO(file_bytes)
        reader = PyPDF2.PdfReader(pdf_io)
        
        full_text = []
        num_pages = len(reader.pages)
        if num_pages == 0:
            raise ValueError("The PDF document has no pages.")
            
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            if text and text.strip():
                full_text.append(text.strip())
                
        if not full_text:
            raise ValueError("No readable text found in the PDF. It might be scanned or image-only. OCR is not supported.")
            
        return "\n\n--- Page Break ---\n\n".join(full_text)
    except Exception as e:
        if isinstance(e, ValueError):
            raise e
        raise ValueError(f"Failed to parse PDF file. Ensure it is a valid, uncorrupted .pdf file. Error: {str(e)}")

def parse_document(file_name: str, file_bytes: bytes) -> str:
    """
    Dispatches file contents to the appropriate parser based on file extension.
    """
    ext = file_name.split(".")[-1].lower()
    
    if ext == "txt":
        return parse_txt(file_bytes)
    elif ext == "docx":
        return parse_docx(file_bytes)
    elif ext == "pdf":
        return parse_pdf(file_bytes)
    else:
        raise ValueError(f"Unsupported file type: .{ext}. Supported formats are .txt, .docx, and .pdf")
