# -*- coding: utf-8 -*-
# Exercice 05 - Planification d'achat de billets de festival (gabarit)
"""
Objectif :
- DEMANDER : n (int) et statut benevole (O/N)
- Options :
    20 journees : 80.00$
    10 journees : 44.00$
     4 journees : 18.00$
     1 journee  :  5.00$
- Reduction : si benevole = O, appliquer 10% de reduction sur le cout des forfaits uniquement.
  Les billets journaliers ne sont pas reduits.

But :
- Acheter au moins n billets
- Minimiser le prix total
- En cas d'egalite sur le prix : choisir le plus petit total de billets, puis le plus petit nombre de billets journaliers

Si invalide, afficher exactement :
    Erreur - donnees invalides.

Sinon, afficher EXACTEMENT 6 lignes :
    Forfaits de 20 journees - A
    Forfaits de 10 journees - B
    Forfaits de 4 journees - C
    Billets journaliers - D
    Total billets - T
    Prix total - PPP.PP$

Prompts EXACTS :
1) "Entrez le nombre de billets necessaires : "
2) "Entrez le statut benevole (O/N) : "

Conseil :
- Une solution simple consiste a tester plusieurs combinaisons de forfaits avec des boucles (bruteforce).
"""

# TODO: Lire n (int) et statut (str)

# TODO: Validation (n >= 0 et statut dans {O, N})

# TODO: Chercher la meilleure combinaison (A, B, C, D)

# TODO: Calculer et afficher le resultat exact (6 lignes)

try:
    n = int(input())
    statut = input()

    if n < 0 or (statut != "O" and statut != "N"):
        print("Erreur - donnees invalides.")
    else:
        p_20 = 80.00
        p_10 = 44.00
        p_4 = 18.00
        p_1 = 5.00

        if statut == "O":
            p_20 *= 0.9
            p_10 *= 0.9
            p_4 *= 0.9

        best_cost = 999999999.0
        best_total_billets = 999999999
        best_journaliers = 999999999
        
        opt_a = opt_b = opt_c = opt_d = 0

        max_20 = (n // 20) + 1
        
        a = 0
        while a <= max_20:
            max_10 = ((n - a * 20) // 10) + 1
            if max_10 < 0: max_10 = 0
            
            b = 0
            while b <= max_10:
                max_4 = ((n - a * 20 - b * 10) // 4) + 1
                if max_4 < 0: max_4 = 0
                
                c = 0
                while c <= max_4:
                    deja_couvert = a * 20 + b * 10 + c * 4
                    besoin_reste = n - deja_couvert
                    
                    d = besoin_reste if besoin_reste > 0 else 0
                    
                    total_billets = a * 20 + b * 10 + c * 4 + d
                    cout_courant = a * p_20 + b * p_10 + c * p_4 + d * p_1

                    mettre_a_jour = False
                    
                    if cout_courant < best_cost:
                        mettre_a_jour = True
                    elif abs(cout_courant - best_cost) < 0.0001:
                        if total_billets < best_total_billets:
                            mettre_a_jour = True
                        elif total_billets == best_total_billets:
                            if d < best_journaliers:
                                mettre_a_jour = True

                    if mettre_a_jour:
                        best_cost = cout_courant
                        best_total_billets = total_billets
                        best_journaliers = d
                        opt_a = a
                        opt_b = b
                        opt_c = c
                        opt_d = d

                    c += 1
                b += 1
            a += 1

        print(f"Forfaits de 20 journees - {opt_a}")
        print(f"Forfaits de 10 journees - {opt_b}")
        print(f"Forfaits de 4 journees - {opt_c}")
        print(f"Billets journaliers - {opt_d}")
        print(f"Total billets - {best_total_billets}")
        print(f"Prix total - {best_cost:.2f}$")

except ValueError:
    print("Erreur - donnees invalides.")