from ingestion.chunk import Chunk, chunk_pages, split_text
from ingestion.extract import Page

EN_TETE = "Les cahiers de La Médiation de l’Assurance – N° 5"


def test_pas_de_chunk_en_trop():
    assert split_text("abcdefghij", 4, 1) == ["abcd", "defg", "ghij"]
    assert split_text("abcdefghij", 4, 2) == ["abcd", "cdef", "efgh", "ghij"]
    assert split_text("abcdefghijk", 4, 2) == ["abcd", "cdef", "efgh", "ghij", "ijk"]
    assert split_text("a", 4, 1) == ["a"]


def test_page_vide_et_numero_de_page():
    pages = [
        Page(doc_id="ME06", page=2, text=" \n"),
        Page(doc_id="ME06", page=15, text="Les enfants dorment le soir."),
    ]
    assert chunk_pages(pages, size=8, overlap=2) == [
        Chunk(doc_id="ME06", page=15, text="Les enfa"),
        Chunk(doc_id="ME06", page=15, text="fants do"),
        Chunk(doc_id="ME06", page=15, text="dorment "),
        Chunk(doc_id="ME06", page=15, text="t le soi"),
        Chunk(doc_id="ME06", page=15, text="oir."),
    ]


def test_en_tete_et_numero_supprimes():
    pages = [
        Page(doc_id="ME06", page=2, text=" \n"),
        Page(doc_id="ME06", page=15, text="Les enfants dorment le soir."),
        Page(doc_id="ME06", page=16, text=f"16/53 \n{EN_TETE}\n Les enfants ne dorment pas du tout."),
        Page(doc_id="ME06", page=17, text=f"17/53 \n{EN_TETE}\n Nous devons nous battre."),
    ]
    assert chunk_pages(pages, size=800, overlap=150) == [
        Chunk(doc_id="ME06", page=15, text="Les enfants dorment le soir."),
        Chunk(doc_id="ME06", page=16, text="Les enfants ne dorment pas du tout."),
        Chunk(doc_id="ME06", page=17, text="Nous devons nous battre."),
    ]


def test_document_d_une_seule_page():
    pages = [Page(doc_id="ME06", page=1, text="Les enfants dorment le soir.")]
    assert chunk_pages(pages, size=800, overlap=150) == [
        Chunk(doc_id="ME06", page=1, text="Les enfants dorment le soir."),
    ]
