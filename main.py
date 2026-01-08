"""Manipulation de mots du corpus français (lecture, filtres, recherches)."""

FILENAME = "corpus.txt"
ALPHABET = list("abcdefghijklmnopqrstuvwxyz")
VOYELLES = list("aeiouy")
CONSONNES = list("bcdfghjklmnpqrstvwxz")


def read_data(filename):
    """Lit un fichier (1 mot par ligne) et retourne la liste des mots (sans '\\n')."""
    with open(filename, "r", encoding="utf-8") as file:
        return [line.strip() for line in file]


def ensemble_mots(filename):
    """Retourne un set des mots contenus dans filename (sans doublons)."""
    return set(read_data(filename))


def mots_de_n_lettres(mots, n):
    """Retourne le sous-ensemble des mots de longueur n."""
    return {mot for mot in mots if len(mot) == n}


def mots_avec(mots, s):
    """Retourne le sous-ensemble des mots contenant la chaîne s."""
    return {mot for mot in mots if s in mot}


def cherche1(mots, start, stop, n):
    """Mots de longueur n commençant par start et finissant par stop."""
    return {
        mot
        for mot in mots
        if len(mot) == n and mot.startswith(start) and mot.endswith(stop)
    }


# pylint: disable=too-many-arguments, too-many-positional-arguments
def cherche2(mots, lstart, lmid, lstop, nmin, nmax):
    """Recherche complexe avec contraintes de début/milieu/fin et longueur."""
    if isinstance(lstart, str):
        lstart = [lstart]
    if isinstance(lmid, str):
        lmid = [lmid]
    if isinstance(lstop, str):
        lstop = [lstop]

    result = set()

    for mot in mots:
        length = len(mot)
        if length < nmin or length > nmax:
            continue

        if not any(mot.startswith(prefix) for prefix in lstart):
            continue
        if not any(mot.endswith(suffix) for suffix in lstop):
            continue

        ok_mid = False
        for mid in lmid:
            pos = mot.find(mid)
            if pos == -1:
                continue
            if pos != 0 and pos + len(mid) != length:
                ok_mid = True
                break

        if ok_mid:
            result.add(mot)

    return result


def main():
    """Fonction principale : exécute quelques tests simples."""
    _ = read_data(FILENAME)
    _ = ensemble_mots(FILENAME)


if __name__ == "__main__":
    main()
