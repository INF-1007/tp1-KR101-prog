# -*- coding: utf-8 -*-
# Exercice 03 - Choisir le meilleur trajet vers le Parc Jean-Drapeau (gabarit)
"""
Objectif :
- DEMANDER : distance (km, float), attente_velo (min, float), temps_metro (min, float), controle (min, float)
- Valider : toutes les valeurs >= 0
- Calculer les temps bruts (minutes) :
    marche = distance * 60 / 5 + controle
    velo   = attente_velo + distance * 60 / 15 + controle
    metro  = temps_metro + controle
- Arrondir chaque temps a la minute superieure (ceil)
- Determiner la/les option(s) minimale(s)

Sortie :
- 1 option gagnante : "Option la plus rapide : marcher." ou "velo." ou "metro."
- 2 options ex-aequo (ordre : marcher, velo, metro) : "Egalite : X et Y."
- 3 options ex-aequo : "Egalite : marcher, velo et metro."

Si invalide, afficher exactement :
    Erreur - donnees invalides.

Prompts EXACTS :
1) "Entrez la distance jusqu'au Parc Jean-Drapeau (en kilometres) : "
2) "Entrez le temps d'attente pour un velo en libre-service (en minutes) : "
3) "Entrez le temps du trajet en metro (en minutes) : "
4) "Entrez le temps de controle a l'entree (en minutes) : "
"""

# TODO: Importer math

# TODO: Lire les 4 valeurs

# TODO: Validation

# TODO: Calculer, arrondir (ceil) et determiner le(s) meilleur(s)

# TODO: Afficher la phrase exacte

import math

try:
    distance = float(input("Distance jusqu'au Parc Jean-Drapeau (en km) : "))
    attente = float(input("Temps d'attente pour un vélo en libre-service (en minutes) : "))
    temps_metro = float(input("Temps du trajet en métro (en minutes) : "))
    controle = float(input("Temps de contrôle à l'entrée du festival (en minutes) : "))

    if distance < 0 or attente < 0 or temps_metro < 0 or controle < 0:
        print("Erreur - donnees invalides.")
    else:

        marche = distance * 60 / 5 + controle
        velo = attente + distance * 60 / 15 + controle
        metro = temps_metro + controle

    
        marche = math.ceil(marche)
        velo = math.ceil(velo)    
        metro == math.ceil(metro)

    
        t_min = marche
        if velo < t_min: 
            t_min = velo
        if metro < t_min: 
            t_min = metro

        # Détermination des options minimales (booléens)
        ok_marche = (marche == t_min)
        ok_velo = (velo == t_min)
        ok_metro = (metro == t_min)

        # Logique de décision et affichage selon l'ordre strict réclamé
        if ok_marche and ok_velo and ok_metro:
            print("Egalite : marcher, velo et metro.")
        elif ok_marche and ok_velo:
            print("Egalite : marcher et velo.")
        elif ok_marche and ok_metro:
            print("Egalite : marcher et metro.")
        elif ok_velo and ok_metro:
            print("Egalite : velo et metro.")
        elif ok_marche:
            print("Option la plus rapide : marcher.")
        elif ok_velo:
            print("Option la plus rapide : velo.")
        elif ok_metro:
            print("Option la plus rapide : metro.")

except ValueError:
    print("Erreur - donnees invalides.")