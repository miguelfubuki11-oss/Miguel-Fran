# Definindo o tabuleiro como uma lista
board = [" " for _ in range(9)]

def print_board():
    """
    Função para imprimir o tabuleiro de forma visual.
    """
    row1 = f"| {board[0]} | {board[1]} | {board[2]} |"
    row2 = f"| {board[3]} | {board[4]} | {board[5]} |"
    row3 = f"| {board[6]} | {board[7]} | {board[8]} |"

    print(row1)
    print(row2)
    print(row3)

def check_win(player):
    """
    Verifica se o jogador atual venceu.
    """
    # Combinações de vitória (linhas, colunas, diagonais)
    win_conditions = [
        # Linhas
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        # Colunas
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        # Diagonais
        [0, 4, 8], [2, 4, 6]
    ]

    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == player:
            return True
    return False

def check_tie():
    """
    Verifica se o jogo empatou.
    """
    return " " not in board

def game():
    """
    Função principal do jogo.
    """
    current_player = "X"
    game_over = False
    
    while not game_over:
        print_board()
        print(f"É a vez do jogador {current_player}")

        try:
            move = int(input("Escolha sua jogada (1-9): ")) - 1
            if 0 <= move <= 8 and board[move] == " ":
                board[move] = current_player
                
                if check_win(current_player):
                    print_board()
                    print(f"Parabéns! O jogador {current_player} venceu!")
                    game_over = True
                elif check_tie():
                    print_board()
                    print("O jogo empatou!")
                    game_over = True
                else:
                    current_player = "O" if current_player == "X" else "X"
            else:
                print("Jogada inválida. Tente novamente.")
        except ValueError:
            print("Entrada inválida. Digite um número de 1 a 9.")

# Inicia o jogo
game()
