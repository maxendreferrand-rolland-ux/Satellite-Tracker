from skyfield.api import wgs84

LATITUDE_RODEZ = 44.35
LONGITUDE_RODEZ = 2.57
HAUTEUR_MINIMALE_DEGRES = 10.0
OBSERVATEUR_RODEZ = wgs84.latlon(LATITUDE_RODEZ, LONGITUDE_RODEZ)
HAUTEUR_SOLEIL_NUIT = -6.0

def calculer_position(satellite, instant):

    position = satellite.at(instant)

    latitude, longitude = wgs84.latlon_of(position)
    altitude = wgs84.height_of(position)
    return latitude.degrees, longitude.degrees, altitude.km

def trouver_evenements(satellite, debut, fin):
    return satellite.find_events(OBSERVATEUR_RODEZ, debut, fin, HAUTEUR_MINIMALE_DEGRES)

def regrouper_passages(instants, evenements):
    passages = []
    passage = None

    for instant, evenement in zip(instants, evenements):
        if evenement == 0:
            passage = {"lever": instant}
        elif evenement == 1:
            if passage is not None: 
                passage["culmination"] = instant
        elif evenement == 2:
            if passage is not None:
                passage["coucher"] = instant
                passages.append(passage)
                passage = None

    return passages

def hauteur_soleil(ephemerides, instant):
    terre = ephemerides["earth"]
    soleil = ephemerides["sun"]
    hauteur, azimut, distance = (terre + OBSERVATEUR_RODEZ).at(instant).observe(soleil).apparent().altaz()
    return hauteur.degrees

def fait_nuit(ephemerides, instant):
    return hauteur_soleil(ephemerides, instant) < HAUTEUR_SOLEIL_NUIT 