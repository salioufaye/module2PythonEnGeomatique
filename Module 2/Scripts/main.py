import geopandas as gpd
import pandas as pd
from pathlib import Path
import logging

#configuration des logs
logging.basicConfig(filename=r"Module 2\Logs\run.log", level=logging.INFO)

logging.info("debut du script")

#gdf=gpd.read_file(r"C:\Users\mameg\OneDrive\Documents\MODULES PYTHON\Module 2\Donnees\Input\zones.shp")
gdf =gpd.read_file("Module 2\Donnees\Input\zones.shp")

#print(gdf.head())
#print(gdf.crs)
#print(gdf.columns)

#*******************************************************************
#filter les entités selon les attributs et expoter le resultat
# afficher la donnee
# filter
# expoter le resultat
#*******************************************************************

# d'abord charger le fichier (avec le chemin relatif)
routes = gpd.read_file("Module 2\Donnees\Input\Routes.shp")

#filtrer ou selection par attribut 
autoroutes=routes[routes["CLASSIFICA"]=="Autoroute"]

#expoter automatiquement les elements filtrés
autoroutes.to_file("Module 2\Donnees\output\Autoroutes.shp")

#verifer le nombre d'entités dans la console
#print(len(autoroutes))


#*******************************************************************
# Projeter automatiquement les donnees
# afficher la couche
# identifier le systeme de coordonnées d'origine
# reprojeter la couche: **EPSF: 32187**
# expoter la couche reprojetée
# lui donner un nom avec le nouveau crs
#*******************************************************************
zone = gpd.read_file("Module 2\Donnees\Input\zones.shp")
print(zone.crs)
zonemtm7 =zone.to_crs("epsg:32187")
print(zonemtm7.crs)
zonemtm7.to_file("Module 2\Donnees\output\zonemtm_epsg_32187.shp")

#*******************************************************************
# charger la couche zonemtm7 depuis le input
# calcule de surface en m carre et l'ajouter à une colonne "surface_m2"
# Calcul perimetre et l'ajouter à un champ "perimetre_m"
# expoter la couche enrichie sous le nom: "zones_mesure.shp"
#*******************************************************************

zonemtm_epsg_32187 =gpd.read_file("Module 2\Donnees\output\zonemtm_epsg_32187.shp")

#Ajout et calcul des champs suferficie, et perimetre
zonemtm_epsg_32187["surface_m2"]= zonemtm_epsg_32187.area
zonemtm_epsg_32187["perimetre_m"]=zonemtm_epsg_32187.length

# exporter la couche enrichie
zonemtm_epsg_32187.to_file("Module 2\Donnees\output\zones_mesure.shp")
#print(zonemtm_epsg_32187)

#*********************************************************************
# Operations d'analyses de proximité et overlay
# Intersection, union, buffer
# charger le shapefile
# creer deux nouvells de geometries
# buffer_100m 
# centroid_geo
# exporter les deux fichiers zones_buffer.shp, zone_centrois.shp
# tester l'intersection, union etc.
# ********************************************************************
#charger le shapefile
zones =gpd.read_file("Module 2\Donnees\output\zonemtm_epsg_32187.shp")

#creer les nouvelles entités
logging.info("creation des buffer et centroid")
zones_buffer = zones.copy()
zones_centroid = zones.copy()

zones_buffer["buffer_100m"]= zones_buffer.buffer(100)
zones_centroid["centroid_geo"]= zones_centroid.centroid

#exporter le buffer
zones_buffer = zones_buffer.set_geometry("buffer_100m")
zones_buffer = zones_buffer.drop(columns=["geometry"], errors ="ignore")
zones_buffer.to_file("Module 2\Donnees\output\zones_buffer.shp")
logging.info("le fichier zone tampon exporté avec succés")

# Exporter la couche des centrides
zones_centroid = zones_centroid.set_geometry("centroid_geo")
zones_centroid = zones_centroid.drop(columns=["geometry"], errors ="igmore")
zones_centroid.to_file("Module 2\Donnees\output\zones_centroid.shp")
logging.info("le fichier centroid exporté avec succés")


#********************************************************************************
#Fusionner plusieurs couches vectorielles
#parcourt automatique du dossier input pour identifier tous les fichiers ".shp"
#charger les shapefile trouvé, à l'aide de geopandas.read_file()
# fusionner toutes les couches en un seul via pandas.concat()
# exporter le resultat final dans output
# verifier que le fichier de sortie cntien bien l'ensemble des entités fusionnées
#********************************************************************************

#charger tous les shp du dossier zone
files =list(Path("Module 2\Donnees\Input\zones").rglob("*.shp"))

# fusionner les couches
merged =gpd.GeoDataFrame(pd.concat([gpd.read_file(f) for f in files], ignore_index=True))
print(merged)

#exporter le resultat
merged.to_file("Module 2\Donnees\output\zone_fusion.shp")

logging.info("fin du script")