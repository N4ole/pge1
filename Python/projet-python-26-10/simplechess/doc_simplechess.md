
```markdown
### Doc simplehcess

- Fonction newBoard :
    -

    Commence par créer une liste vide `board`.
    
    Pour i allant de 0 à n-1 :
        on créé une liste `ligne` vide.
        Pour j allant de 0 à n-1 :
            on ajoute `0` à `ligne`.
        on ajoute `ligne` à `board`.

    Après ça, on place les pions de départ :
        pour j de 0 à n-1 : `board[1][j] = 1` (toute la ligne d'indice 1 devient 1)
        pour j de 0 à n-1 : `board[n-2][j] = 2` (toute la ligne d'indice n-2 devient 2)

    0 = case vide, 1 = joueur 1, 2 = joueur 2


- Fonction displayBoard :
    -

    Pour i allant de 0 à n-1 :
        si i + 1 < 10 : on affiche " <i+1> |" sinon on affiche "<i+1> |" (alignement)
        Pour j de 0 à n-1 :
            v = board[i][j]
            si v == 0 : c = '.'
            si v == 1 : c = 'x'
            si v == 2 : c = 'o'
            on affiche c
    Après les lignes, on affiche une ligne de tirets et les numéros de colonnes.


- Fonction possiblePawn :
    -

    Vérifie si la case (i,j) est bien dans le plateau et contient un pion du joueur.
    Si joueur 1 : on regarde la ligne i+1 (vers le bas). Si joueur 2 : on regarde i-1 (vers le haut).
    Si la case devant est vide -> peut se déplacer.
    Si une des deux diagonales avant contient un pion adverse -> peut se déplacer (capture).


- Fonction possibleDestination :
    -

    Vérifie si la colonne de destination l est dans le plateau et si la destination suit les règles (avancer si case vide, diagonal si capture).


- Fonction move :
    -

    Vide la case source (i,j) et place le joueur en (i_dest, l).


- Fonction lose :
    -

    Parcourt le plateau : si le joueur n'a plus de pions -> perdu. Si aucun pion ne peut bouger -> perdu.


- Fonction simpleChess :
    -

    Boucle principale : affiche le plateau, demande au joueur de choisir un pion puis une colonne de destination, effectue le move, vérifie victoire (arrivée sur la dernière rangée ou l'autre joueur n'a plus de pions), change de joueur.


