from pathlib import Path  # Provides utilities to work with file paths
from pypdf import PdfReader  # Extracts text from PDF documents


def extract_pdf_pages(file_path: str | Path) -> list[dict]:
    # Accpets a file path as a string or Path object and returns a list of dictionaries

    pdf_path = Path(file_path)  # Converts the given file path into a Path object

    if not pdf_path.is_file():  # checks whther the specified file exists
        raise FileNotFoundError(
            f"PDF not found: {pdf_path}"
        )  # Raises an error if the file doesn't exist

    reader = PdfReader(str(pdf_path))  # opens the PDF document for reading

    pages = []  # creates an empty list to store extracted page information

    for page_number, page in enumerate(reader.pages, start=1):
        # Iterates through every PDF page and assigns page numbers starting from 1

        page_text = page.extract_text() or ""
        # Extracts text from the current page; uses an empty string if no text is found

        if (
            page_text.strip()
        ):  # checks whether the extracted page contains meaningful text
            pages.append(
                {  # Adds the extracted page information to our list
                    "page_number": page_number,  # Stores the original PDF page number
                    "text": page_text.strip(),  # Stores the extracted text without surrounding whitespace
                }
            )

    if not pages:  # Checks whether any page contained extractable text
        raise ValueError(
            "No extractable text found in the PDF."
        )  # raises an error if no text was extracted

    return pages  # Returns all extracted pages


def chunk_pages(
    pages: list[dict],  # Accepts the extracted PDF pages
    chunk_size: int = 1000,  # Defines the maximum chunk size in characters
    chunk_overlap: int = 150,  # Defines how many characters overlap between chunks
) -> list[dict]:  # Returns a list containing text chunks and their metadata

    if chunk_size <= 0:  # Chevks whether the chunk size is valid
        raise ValueError(
            "Chunk size must be greater than zero."
        )  # Prevents invalid chunk sizes

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        # Checks whether the overlap is negative or equal to/greater than chunk size
        raise ValueError(
            "Invalid chunk overlap."
        )  # raises an error for invalid overlap values

    chunks = []  # Creates an empty list to store generated chunks

    for page in pages:  # Iterates through each extracted PDF page

        page_number = page["page_number"]  # Retireves the original PDF page number
        page_text = page["text"]  # retieves the extracted text from that page

        start = 0  # Sets the starting character position
        chunk_index = 0  # Tracks the chunk number within the current page

        while start < len(
            page_text
        ):  # Continues until all page text has been processed

            end = start + chunk_size  # calculates where the current chunk should end

            chunk_text = page_text[start:end].strip()
            # Extracts the text between start and end positions and removes surrounding whitespace

            if chunk_text:  # Checks Whether the generated chunk contains text
                chunks.append(
                    {  # Adds the chunk and its metadata to the list
                        "text": chunk_text,  # Stores the actual text content
                        "metadata": {
                            "page_number": page_number,  # Tracks which PDF page this chunk came from
                            "chunk_index": chunk_index,  # Tracks the chunk's position within that page
                        },
                    }
                )

                chunk_index += 1  # Increments the chunk counter for the next chunk

            if end >= len(
                page_text
            ):  # Checks whether we have reached the end of the page text
                break  # Stops the loop because there is no more text to process

            start = end - chunk_overlap
            # Moves the starting position forward while retaining overlapping characters

    return chunks  # returns all generated chunks with their metadata
