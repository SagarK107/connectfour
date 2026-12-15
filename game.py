from constants import *


class Game:
    def __init__(self):
        self.board = [
            [0 for x in range(CONNECT_FOUR_COLS)] for y in range(CONNECT_FOUR_ROWS)
        ]
        self.turn = 1
        self.free = [
            CONNECT_FOUR_ROWS - 1 for x in range(CONNECT_FOUR_ROWS)
        ]  # highlights which row is free for each column

    def play_coin(self, player: int, column: int) -> bool:
        row = self.free[column]
        if row == -1:
            return False
        self.board[row][column] = player
        self.free[column] -= 1
        print(self.free)
        if self.check_win(row, column, player):
            print("win")

        self.turn = 1 if self.turn == 2 else 2

        return True

    def print_board(self):
        for row in self.board:
            print(row)

    def check_row_victory(self, row: int, col: int, player: int) -> bool:
        """
        Checks if a just dropped coin results in a win for the player dropping it.

        Args:
            row (int): Row of the coin dropped
            col (int): Column of the coin dropped
            player (int): Number of player dropping the coin

        Returns:
            bool: True if the player won, False otherwise
        """
        LEFT_STREAK = 0
        RIGHT_STREAK = 0
        left_interrupted = False
        right_interrupted = False
        # TODO: Implement edge check for left streak beyond edges.
        for i in range(4):
            if col - (i + 1) < 0:
                left_interrupted = True
            if not left_interrupted and self.board[row][col - (i + 1)] == player:
                LEFT_STREAK += 1
            else:
                left_interrupted = True

            if col + (i + 1) >= CONNECT_FOUR_COLS:
                right_interrupted = True

            if not right_interrupted and self.board[row][col + (i + 1)] == player:
                RIGHT_STREAK += 1
            else:
                right_interrupted = True

            if LEFT_STREAK + RIGHT_STREAK == 3:
                return True

        print(f"left {LEFT_STREAK}, right {RIGHT_STREAK}")
        return False

    def check_column_victory(self, row: int, col: int, player: int) -> bool:
        for i in range(4):
            if row + i >= CONNECT_FOUR_ROWS:
                return False
            if self.board[row + i][col] != player:
                return False
        return True

    def check_diagonal_victory(self, row: int, col: int, player: int) -> bool:
        # check topleft diagonal
        UP_STREAK = 1

        for i in range(4):
            if row - i > 0 and col - i > 0:
                if self.board[row - i][col - i] == player:
                    UP_STREAK += 1

                else:
                    break
        if UP_STREAK == 4:
            return True

        # check topright diagonal
        UP_STREAK = 1
        for i in range(4):
            if row - i > 0 and col + i < CONNECT_FOUR_COLS:
                if self.board[row - i][col + i] == player:
                    UP_STREAK += 1

                else:
                    break
        if UP_STREAK == 4:
            return True

        # check botleft diagonal
        UP_STREAK = 1
        for i in range(4):
            if row + i < CONNECT_FOUR_ROWS and col - i > 0:
                if self.board[row + i][col - i] == player:
                    UP_STREAK += 1

                else:
                    break
        if UP_STREAK == 4:
            return True

        UP_STREAK = 1
        for i in range(4):
            if row + i < CONNECT_FOUR_ROWS and col + i < CONNECT_FOUR_COLS:
                if self.board[row + i][col + i] == player:
                    UP_STREAK += 1

                else:
                    break

        return UP_STREAK == 4

    def check_win(self, row: int, col: int, player: int) -> bool:
        return (
            self.check_row_victory(row, col, player)
            or self.check_column_victory(row, col, player)
            or self.check_diagonal_victory(row, col, player)
        )
