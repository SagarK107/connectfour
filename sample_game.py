from game import Game

g = Game()
turn = 1
j = 0
sequence = [0, 1, 1, 2, 0, 2, 2, 3, 3, 3]
ls = len(sequence)
while True:
    g.print_board()
    if j < ls:
        g.play_coin(turn, sequence[j])
        j += 1
    else:
        i = int(input("Enter column to play:"))
        g.play_coin(turn, i)
    turn = 1 if turn == 2 else 2
