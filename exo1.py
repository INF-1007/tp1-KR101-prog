# -*- coding: utf-8 -*-
# Exercice 01 - Bilan d'ecoute au festival (gabarit)
"""
Objectif :
- DEMANDER : nom complet, spectacles electroniques, duree electronique, spectacles live, duree live
- Valider : spectacles >= 0 et durees > 0 (entiers)
- Convertir les minutes en format HhMM (minutes sur 2 chiffres)
- Afficher EXACTEMENT 4 lignes :
    Bonjour {nom}
    Electronique: {A} spectacle(s), {He}h{Me:02d} d'ecoute
    Live: {B} spectacle(s), {Hl}h{Ml:02d} d'ecoute
    Total: {Ht}h{Mt:02d}

Si invalide, afficher exactement :
    Erreur - donnees invalides.

Prompts EXACTS a utiliser :
1) "Entrez votre nom complet : "
2) "Entrez le nombre de spectacles electroniques assistes au festival : "
3) "Entrez la duree moyenne d'un spectacle electronique (en minutes) : "
4) "Entrez le nombre de spectacles live assistes au festival : "
5) "Entrez la duree moyenne d'un spectacle live (en minutes) : "
"""

# TODO: Lire le nom (str)

# TODO: Lire les 4 valeurs (int)

# TODO: Valider les donnees (spectacles >= 0, durees > 0)

# TODO: Calculer les minutes totales (electronique, live, total)

# TODO: Convertir en heures/minutes et afficher exactement 4 lignes

try:

    nom = input("Entrez votre nom complet: ")
    nb_electro = int(input("Nombre de spectacles electroniques assistes: "))
    duree_electro = int(input("Duree moyenne par spectacle electronique (minutes): "))
    nb_live = int(input("Nombre de spectacles live assistes: "))
    duree_live = int(input("Duree moyenne par spectacle live (minutes): "))
        
    if nb_electro < 0 or nb_live < 0 or duree_electro <= 0 or duree_live <= 0:
        print("Erreur - donnees invalides.")
    else:
         total_minutes_electro = nb_electro * duree_electro
         total_minutes_live = nb_live * duree_live
         total_minutes_global = total_minutes_electro + total_minutes_live

         h_electro = total_minutes_electro // 60
         m_electro = total_minutes_electro % 60        
         h_live = total_minutes_live // 60
         m_live = total_minutes_live % 60
         h_global = total_minutes_global // 60
         m_global = total_minutes_global % 60

         print(f"Bonjour {nom}")
         print(f"Electronique: {nb_electro} spectacle(s), {h_electro}h{m_electro:02d} d'ecoute")
         print(f"Live: {nb_live} spectacle(s), {h_live}h{m_live:02d} d'ecoute")
         print(f"Total: {h_global}h{m_global:02d}")
         
except ValueError:
        print("Erreur - donnees invalides.")