from pathlib import Path
import pandas as pd
from ingestion.extract import extract_pages
from ingestion.chunk import chunk_pages


catalogue = Path(__file__).resolve().parent.parent / "data/manifest.csv"
data = Path(__file__).resolve().parent.parent / "data"


def read_data_catalogue(pathfile: Path):
    """Lis le catalogue de données et fourni un dictionnaire {id : fichier}"""
    
    mapper = {}
    
    df = pd.read_csv(pathfile)
    ids, fichiers = list(df["id"]), list(df["fichier"])
    
    for id, fichier in zip(ids, fichiers):
        mapper[id] = fichier
    
    return mapper


def chunks_documents(pathfile: Path):
    """Découpe tous les documents en chunks."""
    
    logs = []
    all_chunks = {}
    rapport = {}
    
    if not Path.exists(pathfile):
        raise FileNotFoundError("Ce fichier est introuvable ...")
    
    mapper = read_data_catalogue(pathfile)

    
    for doc_id, document in mapper.items():
        file = Path(data / document).resolve()
        
        if not Path.exists(file):
            logs.append(f"Le fichier '{file}' n'existe pas.")
            continue
        
        try:
            pages = extract_pages(file, doc_id)
        except Exception as e:
            logs.append(f"Extraction du {file} a lévée: {e}")
            continue
      
        pages_with_text = [page for page in pages if len(page.text.strip()) > 2]
        if not pages_with_text:
            logs.append(f"{file} ne contient pas de textes.")
            continue
        
        chunks = chunk_pages(pages=pages, size=800, overlap=150)
        rapport[doc_id] = {"pages": len(pages),
                             "pages vides" : len(pages) - len(pages_with_text),
                             "chunks" : len(chunks)
                            }
    
        all_chunks[doc_id] = chunks
    
    statistics = {"Total pages": 0,
                  "Total pages vides": 0,
                  "Total chunks": 0}
    
    for doc_id in rapport.keys():
        
        statistics["Total pages"] +=  rapport[doc_id]["pages"]
        statistics["Total pages vides"] += rapport[doc_id]["pages vides"]
        statistics["Total chunks"] += rapport[doc_id]["chunks"]
    
    if len(logs) == 0:
        logs.append("Tous les documents ont été découpé en chunks avec succès !")
        
    return all_chunks, rapport, statistics, logs


if __name__ == "__main__":
    all_chunks, rapport, statistics, logs = chunks_documents(catalogue)
    print("Résumé:", rapport)
    print("Stats:", statistics)
    print(f"Journal d'exécution: {"\n".join(logs)}")
    
    chunk_14_ue01 = all_chunks["UE01"][14]
    chunk_15_ue01 = all_chunks["UE01"][15]
    print(chunk_14_ue01)
    print(chunk_15_ue01)
