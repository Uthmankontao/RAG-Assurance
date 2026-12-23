from extract import Page, extract_pages
from pathlib import Path
from collections import Counter



def main():
    PDF_FILENAME = Path(__file__).resolve().parents[2] / "data/6_mediation_conso/lma_cahier_005_prescription_biennale.pdf"
    pages = extract_pages(PDF_FILENAME, "ME06")
    print(find_repeated_lines(pages))
    

    
    
def find_repeated_lines(pages: list[Page]) -> set[str]:
    counter = Counter()
    for page in pages:
        lines = set()
        for line in page.text.split("\n"):
            if line.strip():
                lines.add(line.strip())
        counter.update(lines)
    
    repeated = {key for key, value in counter.items() if value > len(pages)/2}
                
    return repeated
    

    
if __name__ == "__main__":
    main()