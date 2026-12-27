from ingestion.clean import clean_text, find_repeated_lines
from ingestion.extract import Page


def test_garde_le_tiret_des_articles():
    assert clean_text("article L.114-\n1 du Code", set()) == "article L.114-1 du Code"


def test_mot_coupe_par_une_note_inchange():
    assert clean_text("permet-\n\n43", set()) == "permet-\n\n43"


def test_supprime_en_tete_et_numero_de_page():
    assert clean_text("15/53\nEn-tête\nLe texte.", {"En-tête"}) == "Le texte."


def test_garde_une_fraction_dans_une_phrase():
    assert clean_text("le ratio est de 15/53", set()) == "le ratio est de 15/53"


def test_recolle_les_mots_coupes_par_un_tiret_conditionnel():
    assert clean_text("une entre\xad\nprise de réassurance", set()) == "une entreprise de réassurance"


def test_supprime_les_tirets_conditionnels_restants():
    assert clean_text("la réas\xadsurance", set()) == "la réassurance"


def test_remplace_les_espaces_insecables():
    assert clean_text("article\xa02", set()) == "article 2"


def test_les_deux_sortes_de_tirets_ensemble():
    texte = "L’entre\xad\nprise applique l’article\xa0L.114-\n1."
    assert clean_text(texte, set()) == "L’entreprise applique l’article L.114-1."


def test_ligne_repetee_sur_une_seule_page_non_detectee():
    pages = [
        Page(doc_id="T", page=1, text="Oui\nOui"),
        Page(doc_id="T", page=2, text="Non"),
        Page(doc_id="T", page=3, text="Peut-être"),
    ]
    assert find_repeated_lines(pages) == set()
