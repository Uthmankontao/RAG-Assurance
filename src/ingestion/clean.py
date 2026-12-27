from ingestion.extract import Page, extract_pages
from pathlib import Path
from collections import Counter
import re


def main():
    PDF_FILENAME = Path(__file__).resolve().parents[2] / "data/6_mediation_conso/lma_cahier_005_prescription_biennale.pdf"
    pages = extract_pages(PDF_FILENAME, "ME06")
    repeated = find_repeated_lines(pages)
    for page in pages:
        text = clean_text(page.text, repeated)
        for m in re.finditer(r"\S*-\n\s*\S+", text):
            print(page.page, repr(m.group()))
    

    
def find_repeated_lines(pages: list[Page]) -> set[str]:
    pages_with_text = [page for page in pages if page.text.strip()]
    if len(pages_with_text) < 2:
        return set()
    counter = Counter()
    for page in pages_with_text:
        lines = set()
        for line in page.text.split("\n"):
            if line.strip():
                lines.add(line.strip())
        counter.update(lines)
    
    repeated = {key for key, value in counter.items() if value > len(pages_with_text)/2}
                
    return repeated
    
    
def clean_text(text: str, repeated: set[str]) -> str:
    kept = []
    regex = r"\d+/\d+"
    for line in text.split("\n"):
        if line.strip() in repeated or re.fullmatch(regex, line.strip()):
            continue
        kept.append(line.strip())
    text = "\n".join(kept).strip()
    text = text.replace("\xad\n", "") 
    text = text.replace("\xad", "")
    text = text.replace("\xa0", " ")
    return re.sub(r"(\S)-\n(\S)", r"\1-\2", text)
        

    
if __name__ == "__main__":
    main()