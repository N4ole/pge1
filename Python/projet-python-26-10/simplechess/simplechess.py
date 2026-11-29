# SimpleChess
def newBoard(n):
    board = []
    for i in range(n):
        ligne = []
        for j in range(n):
            ligne.append(0)
        board.append(ligne)

    for j in range(n):
        board[1][j] = 1
    for j in range(n):
        board[n - 2][j] = 2

    return board


def displayBoard(board, n):
    for i in range(n):
        if i + 1 < 10:
            print(" " + str(i + 1) + " |", end=" ")
        else:
            print(str(i + 1) + " |", end=" ")

        for j in range(n):
            v = board[i][j]
            if v == 0:
                c = "."
            elif v == 1:
                c = "x"
            else:
                c = "o"
            print(c, end=" ")
        print()
    print("     " + "‾" * (2 * n - 1))
    print("     ", end="")
    for c in range(1, n + 1):
        print(c, end=" ")
    print()


def possiblePawn(board, n, player, i, j):
    if i < 0 or i >= n or j < 0 or j >= n:
        return False
    if board[i][j] != player:
        return False

    if player == 1:
        i_dest = i + 1
        opp = 2
    else:
        i_dest = i - 1
        opp = 1

    if i_dest < 0 or i_dest >= n:
        return False

    if board[i_dest][j] == 0:
        return True

    if j - 1 >= 0 and board[i_dest][j - 1] == opp:
        return True

    if j + 1 < n and board[i_dest][j + 1] == opp:
        return True

    return False


def selectPawn(board, n, player):
    while True:
        print("Au joueur", player, ": sélectionner un pion à déplacer")
        try:
            ligne = int(input("Choisir la ligne d'un pion : "))
            colonne = int(input("Choisir la colonne correspondante : "))
        except:
            print("Entrée invalide. Recommencez.")
            continue

        i = ligne - 1
        j = colonne - 1

        if i < 0 or i >= n or j < 0 or j >= n:
            print("Coordonnées hors plateau. Recommencez.")
            continue

        if possiblePawn(board, n, player, i, j):
            return i, j
        else:
            print("Ce pion ne peut pas se déplacer (ou n'est pas à vous). Recommencez.")


def possibleDestination(board, n, player, i, j, l):
    if i < 0 or i >= n or j < 0 or j >= n:
        return False
    if l < 0 or l >= n:
        return False
    if board[i][j] != player:
        return False

    if player == 1:
        i_dest = i + 1
        opp = 2
    else:
        i_dest = i - 1
        opp = 1

    if i_dest < 0 or i_dest >= n:
        return False


    if l == j and board[i_dest][l] == 0:
        return True


    if (l == j - 1 or l == j + 1) and board[i_dest][l] == opp:
        return True

    return False


def selectDestination(board, n, directions, player, i, j):

    if player == 1:
        i_dest = i + 1
    else:
        i_dest = i - 1
    print("Ligne d'arrivée :", i_dest + 1)

    while True:
        try:
            col = int(input("Choisir la colonne de la destination : "))
        except:
            print("Entrée invalide. Recommencez.")
            continue

        l = col - 1
        if possibleDestination(board, n, player, i, j, l):
            return l
        else:
            print("Destination invalide au regard des règles. Recommencez.")


def move(board, n, player, i, j, l):
    if player == 1:
        i_dest = i + 1
    else:
        i_dest = i - 1

    board[i][j] = 0
    board[i_dest][l] = player


def lose(board, n, player):
    has_pawn = False
    can_move = False

    for i in range(n):
        for j in range(n):
            if board[i][j] == player:
                has_pawn = True
                if possiblePawn(board, n, player, i, j):
                    can_move = True
                    break
        if can_move:
            break

    if not has_pawn:
        return True
    if not can_move:
        return True
    return False


def simpleChess(n):

    board = newBoard(n)
    player = 1

    while True:
        displayBoard(board, n)

        if lose(board, n, player):
            if player == 1:
                gagnant = 2
            else:
                gagnant = 1
            print("Vainqueur :", gagnant)
            break

        i, j = selectPawn(board, n, player)


        l = selectDestination(board, n, None, player, i, j)


        move(board, n, player, i, j, l)


        if player == 1:
            i_dest = i + 1
            if i_dest == n - 1:
                displayBoard(board, n)
                print("Vainqueur :", player)
                break
        else:
            i_dest = i - 1
            if i_dest == 0:
                displayBoard(board, n)
                print("Vainqueur :", player)
                break


        if player == 1:
            player = 2
        else:
            player = 1



if __name__ == "__main__":
    simpleChess(6)
