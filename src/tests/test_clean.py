from clean import clean_text

def test_garde_le_tiret_des_articles():
    assert clean_text("article L.114-\n1 du Code", set()) == "article L.114-1 du Code" 
    assert clean_text("")