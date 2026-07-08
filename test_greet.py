from greet import koszont


def test_koszont_alap():
    assert koszont("Anna") == "Szia, Anna!"


def test_koszont_mas_nev():
    assert koszont("Béla") == "Szia, Béla!"


def test_koszont_ures_nev():
    assert koszont("") == "Szia, !"
