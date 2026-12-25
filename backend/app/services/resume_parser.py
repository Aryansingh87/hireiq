import fitz  # PyMuPDF

MAX_PAGES = 10
MIN_TEXT_LENGTH = 50


class ResumeParseError(Exception):
    """Raised when a resume cannot be read."""


def clean_text(text: str) -> str:
    """Collapse extra spaces and drop empty lines."""
    lines = [" ".join(line.split()) for line in text.splitlines()]
    return "\n".join(line for line in lines if line)


def extract_text_from_pdf(data: bytes) -> str:
    try:
        doc = fitz.open(stream=data, filetype="pdf")
    except Exception as exc:
        raise ResumeParseError("Could not open the PDF file") from exc

    with doc:
        if doc.page_count > MAX_PAGES:
            raise ResumeParseError(f"Resume has more than {MAX_PAGES} pages")
        raw = "\n".join(page.get_text() for page in doc)

    text = clean_text(raw)
    if len(text) < MIN_TEXT_LENGTH:
        raise ResumeParseError(
            "No readable text found. The PDF may be a scanned image."
        )
    return text