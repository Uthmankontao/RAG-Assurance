from ingestion.extract import Page, extract_pages
from ingestion.clean import clean_text, find_repeated_lines
from dataclasses import dataclass
from pathlib import Path

@dataclass
class Chunk():
    doc_id : str
    page: int
    text: str

        
def split_text(text: str, size: int, overlap: int) -> list[str]:
    chunks = []
    for i in range(0, len(text), size-overlap):
        chunk = text[i:i+size]
        chunks.append(chunk)
        if i+size >= len(text):
            break
    return chunks
        
           
def chunk_pages(pages: list[Page], size: int, overlap: int) -> list[Chunk]:
    """Créer une liste de chunks de toutes les pages du document."""
    
    all_chunks = []
    repeated_lines = find_repeated_lines(pages)
    
    for page in pages:
        texte = clean_text(page.text, repeated_lines)
        list_of_chunks = split_text(texte, size, overlap)   
        for chunk in list_of_chunks:
            new_chunk = Chunk(
                doc_id= page.doc_id,
                page= page.page,
                text=chunk
            )
            all_chunks.append(new_chunk)
    return all_chunks

    
def main():
    PDF_FILENAME = Path(__file__).resolve().parents[2] / "data/6_mediation_conso/lma_cahier_005_prescription_biennale.pdf"
    pages = extract_pages(PDF_FILENAME, "ME06")
    chunks = chunk_pages(pages, 800, 150)
    print(f"Nombre de chunks au total = {len(chunks)}")
    print(chunks[0])
              
    
if __name__ == "__main__":
    main()