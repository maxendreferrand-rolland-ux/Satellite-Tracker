from zoneinfo import ZoneInfo
from skyfield.api import load
from tracker.calculs import calculer_position, trouver_evenements, regrouper_passages

URL_STATIONS = "https://celestrak.org/NORAD/elements/gp.php?GROUP=stations&FORMAT=tle"

AGE_MAX_JOURS = 1

NOM_FICHIER = "stations.tle"

FUSEAU_FRANCE = ZoneInfo("Europe/Paris")

def formater_heure(instant):
    date_locale = instant.astimezone(FUSEAU_FRANCE)
    return date_locale.strftime("%d/%m %H:%M")

def charger_satellites():
    if not load.exists(NOM_FICHIER) or load.days_old(NOM_FICHIER) > AGE_MAX_JOURS:
        load.download(URL_STATIONS, filename=NOM_FICHIER)

    liste_satellites = load.tle_file(NOM_FICHIER)
    satellites = {}
    for satellite in liste_satellites:
        satellites[satellite.name] = satellite

    return satellites

def afficher_position(satellite):
    maintenant = load.timescale().now()
    latitude, longitude, altitude = calculer_position(satellite, maintenant)

    print("\n" + satellite.name)
    print("Latitude :", round(latitude, 2))
    print("Longitude :", round(longitude, 2))
    print("Altitude :", round(altitude, 2), "km")

def charger_ephemerides():
    return load("de421.bsp")



if __name__ == "__main__":
    satellites = charger_satellites()
    iss = satellites["ISS (ZARYA)"]
    tian = satellites["CSS (TIANHE)"]
    liste = [iss, tian]
    for satellite in liste : 
        afficher_position(satellite)
    maintenant = load.timescale().now()
    instants, evenements = trouver_evenements(iss, maintenant, maintenant + 1)
    passages = regrouper_passages(instants, evenements)
    print("\nPassages de l'ISS au-dessus de Rodez (24 h, heure française) :")
    for passage in passages:
        print(
            "Lever", formater_heure(passage["lever"]),
            "| Culmination", formater_heure(passage["culmination"]),
            "| Coucher", formater_heure(passage["coucher"]),
        )
    