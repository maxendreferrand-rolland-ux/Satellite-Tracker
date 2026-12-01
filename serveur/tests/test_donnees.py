from skyfield.api import load
from tracker.donnees import formater_heure

def test_formater_heure_hiver():
    instant = load.timescale().utc(2026, 12, 18, 18, 24)

    texte = formater_heure(instant)

    assert texte == "18/12 19:24"

def test_formater_heure_ete():
    instant = load.timescale().utc(2026, 7, 1, 12, 0)

    texte = formater_heure(instant)

    assert texte == "01/07 14:00"