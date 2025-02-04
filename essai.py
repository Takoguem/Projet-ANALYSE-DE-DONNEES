# Importation des bibliothèques nécessaires
import requests                    # Pour envoyer des requêtes HTTP et récupérer le code HTML
from bs4 import BeautifulSoup       # Pour analyser et extraire les données du HTML


# ------------------- ÉTAPE 1 : Accéder à la page principale -------------------

url = "https://books.toscrape.com/"     # URL de base du site web
page = requests.get(url)                # Envoie une requête GET au site pour obtenir la page HTML
soup = BeautifulSoup(page.content, 'html.parser')   # Analyse du contenu HTML avec BeautifulSoup

 



# ------------------- ÉTAPE 2 : Récupération de la liste des livres -------------------

livres = soup.find_all("h3")            # Trouve toutes les balises <h3> (chaque livre sur la page)


# ------------------- ÉTAPE 3 : Création de la liste d’URLs pour chaque livre -------------------

url_livres = [url + livre.a['href'] for livre in livres]   # Construit les URLs complètes des pages de chaque livre
print(url_livres)                                            


# ------------------- ÉTAPE 4 : Boucle sur chaque page de livre pour extraire les données -------------------

liste = []                             # Liste vide pour stocker les infos de tous les livres

for url_liv in url_livres:             # Pour chaque lien de livre...
    reponse = requests.get(url_liv)    # Envoie une requête GET pour obtenir la page du livre
    soup = BeautifulSoup(reponse.content, 'html.parser')   # Analyse du contenu HTML de la page du livre

    # Extraction du titre du livre (dans la balise <h1>)
    titre = soup.find("h1").text.strip()

    # Extraction du prix (balise <p> avec classe "price_color")
    prix = soup.find("p", class_="price_color")
    prix = prix.text.strip() #if prix else "N/A"


    # Extraction de la disponibilité (balise <p> avec classe "instock availability")
    availability = soup.find("p", class_="instock availability").text.strip()

    # Extraction de la description du livre :
    # - On cherche le <div id="product_description">
    # - Puis on prend le paragraphe <p> qui le suit immédiatement
    description = soup.find("div", id="product_description").find_next("p").text.strip()

    # Extraction de l’UPC (identifiant unique du produit) — premier <td> du tableau
    upc = soup.find("td").text.strip()

   
    
