from dataclasses import dataclass
from pathlib import Path
import pymupdf



@dataclass
class Page:
    doc_id : str
    page : int
    text : str


def main():
    
    PDF_FILENAME = Path(__file__).resolve().parents[2] / "data/6_mediation_conso/lma_cahier_005_prescription_biennale.pdf"
    document = extract_pages(PDF_FILENAME, "ME06")
    print(f"Nombre de pages: {len(document)}")
    
    empty_page = []
    for page in document:
        if not page.text.strip():
            empty_page.append(page.page)
    print(f"Les pages vides sont: {empty_page}")
    

    print(document[14].text)
    print()
    print(document[15].text)
    

def extract_pages(path: Path, doc_id: str) -> list[Page]:
    """
    Cette fonction retourne une liste de pages du document pdf.
    """
    
    all_pages = []

    with pymupdf.open(path) as document:
        for num, page in enumerate(document, start=1):
            new_page = Page(
                doc_id= doc_id,
                page= num,
                text= page.get_text()
            )
            all_pages.append(new_page)

    return all_pages
    
    
if __name__ == "__main__":
    main()