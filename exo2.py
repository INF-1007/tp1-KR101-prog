# Exercice 02 - Affluence sur les scenes (P a W) (gabarit)
"""
Objectif :
- Lire 8 entiers (un par ligne) : personnes devant les scenes P, Q, R, S, T, U, V, W (dans cet ordre)
- Valider : chaque valeur est un entier >= 0
    -> sinon afficher EXACTEMENT : "Erreur - donnees invalides."
- Calculer l'intensite brute par scene : intensite = personnes * facteur
- Normaliser sur 0..10 avec un arrondi half-up :
    - maxI = max(intensites)
    - si maxI == 0 : niveaux = [0]*8
    - sinon : niveau = int((intensite / maxI) * 10 + 0.5), borne dans [0,10]
- Afficher une grille verticale :
    - lignes 10 a 1
    - colonnes P a W
    - afficher "❚" si niveau_scene >= niveau_ligne sinon "."
    - un espace entre chaque cellule
    - format de ligne : "{ligne:2} | <8 cellules>"
    - derniere ligne : "     P Q R S T U V W"
"""

FACTEURS = [1.20, 1.15, 1.05, 0.90, 0.90, 1.05, 1.15, 1.20]

# TODO: Lire 8 entiers (un par ligne) dans une liste personnes
#       En cas d'erreur de conversion ou valeur negative -> afficher le message d'erreur et quitter

# TODO: Calculer les intensites brutes (liste de 8 floats)

# TODO: Calculer les niveaux normalises (liste de 8 entiers dans [0,10])

# TODO: Afficher la grille (10 lignes) puis la ligne des labels

try:
    # Lecture des 8 entrées obligatoires une par une
    p_val = int(input("Nombre de personnes devant la scène P : "))
    q_val = int(input("Nombre de personnes devant la scène Q : "))
    r_val = int(input("Nombre de personnes devant la scène R : "))
    s_val = int(input("Nombre de personnes devant la scène S : "))
    t_val = int(input("Nombre de personnes devant la scène T : "))
    u_val = int(input("Nombre de personnes devant la scène U : "))
    v_val = int(input("Nombre de personnes devant la scène V : "))
    w_val = int(input("Nombre de personnes devant la scène W : "))

    if p_val < 0 or q_val < 0 or r_val < 0 or s_val < 0 or t_val < 0 or u_val < 0 or v_val < 0 or w_val < 0:
        print("Erreur - donnees invalides.")
    else:

        Int_p = p_val * 1.20
        Int_q = q_val * 1.15
        Int_r = r_val * 1.05
        Int_s = s_val * 0.90
        Int_t = t_val * 0.90
        Int_u = u_val * 1.05
        Int_v = v_val * 1.15
        Int_w = w_val * 1.20


        maxI = Int_p
        if Int_q > maxI: maxI = Int_q
        if Int_r > maxI: maxI = Int_r
        if Int_s > maxI: maxI = Int_s
        if Int_t > maxI: maxI = Int_t
        if Int_u > maxI: maxI = Int_u
        if Int_v > maxI: maxI = Int_v
        if Int_w > maxI: maxI = Int_w


        if maxI == 0:
            niv_p = niv_q = niv_r = niv_s = niv_t = niv_u = niv_v = niv_w = 0
        else:
            niv_p = int((Int_p / maxI) * 10 + 0.5)
            niv_q = int((Int_q / maxI) * 10 + 0.5)
            niv_r = int((Int_r / maxI) * 10 + 0.5)
            niv_s = int((Int_s / maxI) * 10 + 0.5)
            niv_t = int((Int_t / maxI) * 10 + 0.5)
            niv_u = int((Int_u / maxI) * 10 + 0.5)
            niv_v = int((Int_v / maxI) * 10 + 0.5)
            niv_w = int((Int_w / maxI) * 10 + 0.5)


        ligne = 10
        while ligne >= 1:

            sym_p = "❚" if niv_p >= ligne else "."
            sym_q = "❚" if niv_q >= ligne else "."
            sym_r = "❚" if niv_r >= ligne else "."
            sym_s = "❚" if niv_s >= ligne else "."
            sym_t = "❚" if niv_t >= ligne else "."
            sym_u = "❚" if niv_u >= ligne else "."
            sym_v = "❚" if niv_v >= ligne else "."
            sym_w = "❚" if niv_w >= ligne else "."
            

            prefixe = f"{ligne} |" if ligne == 10 else f" {ligne} |"
            print(f"{prefixe} {sym_p} {sym_q} {sym_r} {sym_s} {sym_t} {sym_u} {sym_v} {sym_w}")
            ligne -= 1
            
        # Affichage de la ligne finale des labels
        print("     P Q R S T U V W")

except ValueError:
    print("Erreur - donnees invalides.")