from twttr import shorten

def test_shorten():
    assert shorten("You Don't Know What They Do To Us In Prison") == "Y Dn't Knw Wht Thy D T s n Prsn"

def test_nums():
    assert shorten("Baby 123!") == "Bby 123!"
