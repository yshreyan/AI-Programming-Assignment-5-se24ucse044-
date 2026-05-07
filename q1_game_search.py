import math
import random
import copy

print("====================================")
print("GAME SEARCH ALGORITHMS")
print("1. Minimax")
print("2. Alpha-Beta")
print("3. Heuristic Alpha-Beta")
print("4. Monte Carlo Tree Search")
print("====================================")

board = [' ' for _ in range(9)]


def print_board(b):
    for i in range(0, 9, 3):
        print(b[i], "|", b[i+1], "|", b[i+2])
        print("-" * 10)


def check_winner(b, player):

    wins = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    for w in wins:
        if b[w[0]] == b[w[1]] == b[w[2]] == player:
            return True

    return False


def draw(b):
    return ' ' not in b


# ---------------- MINIMAX ----------------

def minimax(b, is_max):

    if check_winner(b, 'O'):
        return 1

    if check_winner(b, 'X'):
        return -1

    if draw(b):
        return 0

    if is_max:

        best = -math.inf

        for i in range(9):

            if b[i] == ' ':

                b[i] = 'O'

                score = minimax(b, False)

                b[i] = ' '

                best = max(best, score)

        return best

    else:

        best = math.inf

        for i in range(9):

            if b[i] == ' ':

                b[i] = 'X'

                score = minimax(b, True)

                b[i] = ' '

                best = min(best, score)

        return best


# ---------------- ALPHA BETA ----------------

def alpha_beta(b, depth, alpha, beta, is_max):

    if check_winner(b, 'O'):
        return 1

    if check_winner(b, 'X'):
        return -1

    if draw(b):
        return 0

    if is_max:

        best = -math.inf

        for i in range(9):

            if b[i] == ' ':

                b[i] = 'O'

                score = alpha_beta(b, depth+1, alpha, beta, False)

                b[i] = ' '

                best = max(best, score)

                alpha = max(alpha, best)

                if beta <= alpha:
                    break

        return best

    else:

        best = math.inf

        for i in range(9):

            if b[i] == ' ':

                b[i] = 'X'

                score = alpha_beta(b, depth+1, alpha, beta, True)

                b[i] = ' '

                best = min(best, score)

                beta = min(beta, best)

                if beta <= alpha:
                    break

        return best


# ---------------- HEURISTIC ----------------

def heuristic(b):

    score = 0

    center = 4

    if b[center] == 'O':
        score += 3

    if b[center] == 'X':
        score -= 3

    return score


def heuristic_alpha_beta(b, depth, alpha, beta, is_max):

    if check_winner(b, 'O'):
        return 100

    if check_winner(b, 'X'):
        return -100

    if draw(b):
        return 0

    if depth == 3:
        return heuristic(b)

    if is_max:

        best = -math.inf

        for i in range(9):

            if b[i] == ' ':

                b[i] = 'O'

                score = heuristic_alpha_beta(
                    b, depth+1, alpha, beta, False
                )

                b[i] = ' '

                best = max(best, score)

                alpha = max(alpha, best)

                if beta <= alpha:
                    break

        return best

    else:

        best = math.inf

        for i in range(9):

            if b[i] == ' ':

                b[i] = 'X'

                score = heuristic_alpha_beta(
                    b, depth+1, alpha, beta, True
                )

                b[i] = ' '

                best = min(best, score)

                beta = min(beta, best)

                if beta <= alpha:
                    break

        return best


# ---------------- MCTS ----------------

class Node:

    def __init__(self, board, player, parent=None):

        self.board = board

        self.player = player

        self.parent = parent

        self.children = []

        self.wins = 0

        self.visits = 0


def available_moves(b):

    return [i for i in range(9) if b[i] == ' ']


def simulate(board, player):

    temp = copy.deepcopy(board)

    current = player

    while True:

        if check_winner(temp, 'X'):
            return 'X'

        if check_winner(temp, 'O'):
            return 'O'

        if draw(temp):
            return 'Draw'

        move = random.choice(available_moves(temp))

        temp[move] = current

        current = 'O' if current == 'X' else 'X'


def uct(node):

    if node.visits == 0:
        return math.inf

    return (
        (node.wins / node.visits)
        +
        math.sqrt(2 * math.log(node.parent.visits) / node.visits)
    )


print("\nAlgorithms Implemented Successfully")