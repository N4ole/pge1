# Generateur de plateaux aleatoires pour le mode custom
# Utilise pour le mode personnalisable (3 a 6 plateaux)

import random
from core.hex_grid import all_cells

# Nombre de trous par couche, de la plus profonde a la surface
NB_TROUS = [1, 4, 8, 13, 19, 26]

# Nb de cases speciales par plateau
NB_SPECIALES = 4


def generer_plateaux(n_couches, rayon=4):
    """Cree des plateaux avec des trous aleatoires.
    On s'assure que 2 plateaux consecutifs n'ont pas de trous au meme endroit."""

    cases = all_cells(rayon)
    nb_trous_par_couche = NB_TROUS[:n_couches]

    trous_par_couche = {}
    speciales_par_couche = {}
    trous_precedents = set()

    for idx in range(n_couches):
        nb = nb_trous_par_couche[idx]

        # Couche du fond : toujours le trou central (Pelle d'Or)
        if idx == 0:
            trous = {(0, 0)}
            trous_precedents = trous
            spec = _placer_speciales(cases, trous, NB_SPECIALES)
            trous_par_couche[idx] = list(trous)
            speciales_par_couche[idx] = spec
            continue

        # On retire les positions deja utilisees par le plateau d'avant
        dispo = [c for c in cases if c not in trous_precedents]

        # Si pas assez de place, on prend tout
        if len(dispo) < nb:
            dispo = list(set(cases))

        trous = set(random.sample(dispo, min(nb, len(dispo))))

        # Pas de speciales sur la surface (plateau du haut)
        if idx == n_couches - 1:
            spec = []
        else:
            spec = _placer_speciales(cases, trous, NB_SPECIALES)

        trous_par_couche[idx] = list(trous)
        speciales_par_couche[idx] = spec
        trous_precedents = trous

    return trous_par_couche, speciales_par_couche


def _placer_speciales(cases, trous, nb):
    """Place des cases speciales sur des positions libres (pas trou, pas centre)."""
    dispo = [c for c in cases if c not in trous and c != (0, 0)]
    if len(dispo) < nb:
        return dispo
    return random.sample(dispo, nb)


def disques_custom(n_couches):
    """Renvoie la liste des disques selon le nombre de plateaux."""
    if n_couches <= 4:
        return [1, 2, 2, 3, 3, 4]
    elif n_couches == 5:
        return [0, 1, 2, 2, 3, 3, 4]
    else:
        return [0, 1, 1, 2, 2, 3, 3, 4]


def pions_custom(n_joueurs, n_couches):
    """Calcule combien de pions par joueur en mode custom."""
    trous_surface = NB_TROUS[n_couches - 1]
    total_cases = len(all_cells(4))  # 61
    places_libres = total_cases - trous_surface
    max_par_joueur = places_libres // n_joueurs

    base = {2: 10, 3: 7, 4: 6}
    nb = base.get(n_joueurs, 6)

    # On ajuste un peu selon le nb de plateaux
    if n_couches == 3:
        nb = min(nb, max_par_joueur, 8)
    elif n_couches == 5:
        nb = min(nb + 1, max_par_joueur, 12)
    elif n_couches == 6:
        nb = min(nb + 2, max_par_joueur, 14)
    else:
        nb = min(nb, max_par_joueur)

    return max(4, nb)
