import pytest
from skyfield.api import load
from tracker.donnees import charger_satellites, charger_ephemerides
from tracker.calculs import calculer_position, regrouper_passages, hauteur_soleil, fait_nuit

@pytest.fixture
def position_iss():
    iss = charger_satellites()["ISS (ZARYA)"]
    maintenant = load.timescale().now()
    return calculer_position(iss, maintenant)

@pytest.fixture
def ephemerides():
    return charger_ephemerides()


def test_charger_satellites_contient_iss():

    assert "ISS (ZARYA)" in charger_satellites() 

def test_longitude_iss_valide(position_iss):

    latitude, longitude, altitude = position_iss

    assert -180 <= longitude <= 180

def test_latitude_iss_limitee_par_inclinaison(position_iss):

    latitude, longitude, altitude = position_iss

    assert abs(latitude) < 52


def test_altitude_iss_valide(position_iss):

    latitude, longitude, altitude = position_iss

    assert 370 <= altitude <= 460

def test_regrouper_deux_passages_complets():
    instants = [1, 2, 3, 4, 5, 6]
    evenements = [0, 1, 2, 0, 1, 2]

    passages = regrouper_passages(instants, evenements)

    assert len(passages) == 2
    assert passages[0] == {"lever": 1, "culmination": 2, "coucher": 3}

def test_regrouper_ignore_passages_incomplets():
    instants = [1, 2, 3, 4, 5, 6]
    evenements = [1, 2, 0, 1, 2, 0]

    passages = regrouper_passages(instants, evenements)

    assert len(passages) == 1

def test_soleil_haut_a_midi_en_ete(ephemerides):
    instant = load.timescale().utc(2026, 6, 21, 12, 0)
    hauteur = hauteur_soleil(ephemerides,instant)
    assert hauteur > 60

def test_ne_fait_pas_nuit_a_midi(ephemerides):
    instant = load.timescale().utc(2026, 6, 21, 12, 0)
    assert not fait_nuit(ephemerides, instant)
     

def test_fait_nuit_a_minuit_en_hiver(ephemerides):
    instant = load.timescale().utc(2026, 12, 21, 0, 0)
    assert fait_nuit(ephemerides, instant)