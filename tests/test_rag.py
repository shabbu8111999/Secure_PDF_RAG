from pathlib import Path  # Handles file paths
import pytest  # Provides testing utilities


from app.rag.ingestion import (
    extract_pdf_pages,
    chunk_pages,
)  # import our ingestion functions

PDF_PATH = Path("data/sample_rag_document.pdf")  # Defines the path to our sample PDF


def test_extract_pdf_pages():
    # Tests whether text can be extracted from an actual PDF

    pages = extract_pdf_pages(PDF_PATH)

    assert len(pages) > 0  # Checks that at least one page was extracted
    assert isinstance(pages[0]["text"], str)  # Checks that extracted content is text
    assert isinstance(
        pages[0]["page_number"], int
    )  # Checks that page number is an integer


def test_chunk_pages():
    # Tests whether text is divided into the expected chunks

    pages = [
        {
            "page_number": 1,  # Assigns a page number for testing
            "text": "A"
            * 2500,  # Creates a long string of 2500 'A' characters to compare against chunking
        }
    ]

    chunks = chunk_pages(pages, chunk_size=1000, chunk_overlap=150)

    assert len(chunks) == 3  # 2500 characters should produce 3 chunks
    assert len(chunks[0]["text"]) == 1000  # Checks the first chunks size

    assert chunks[0]["text"][-150:] == chunks[1]["text"][:150]
    # Confirms that 150 characters overlap between consecutive chunks

    assert chunks[0]["metadata"]["page_number"] == 1
    # Checks that page metadata is preserved


def test_invalid_chunk_overlap():
    # Checks whether invalid overlap values are rejected

    pages = [{"page_number": 1, "text": "Sample text"}]

    with pytest.raises(ValueError):
        chunk_pages(pages, chunk_size=1000, chunk_overlap=1000)
