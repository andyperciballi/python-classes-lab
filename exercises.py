import random

class Game():
    wins = {'X': 0, 'O': 0}

    def __init__(self):
        self.turn = 'X'
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }

    def play_game(self):
        print("Welcome to Tic-Tac-Toe!")
        while not self.winner and not self.tie:
            self.render()
            self.get_move()
            self.check_for_winner()
            self.check_for_tie()
            self.turn = 'O' if self.turn == 'X' else 'X'
        self.render()
        self.print_record()
        self.play_again()

    def print_board(self):
        b = self.board
        print(f"""
        A   B   C
    1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
        ----------
    2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
        ----------
    3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
  """)

    def print_message(self):
        if self.tie:
            print("Tie game!")
        elif self.winner:
            print(f"{self.winner} wins the game!")
        else:
            print(f"It's player {self.turn}'s turn!")

    def render(self):
        self.print_board()
        self.print_message()

    def get_move(self):
        while True:
            move = input("Enter a valid move (example: A1): ").lower()
            if move in self.board and self.board[move] is None:
                self.board[move] = self.turn
                break
            else:
                print("Invalid move! Either that space is taken or the input is incorrect. Try again.")

    def check_for_winner(self):
        b = self.board
        if b['a1'] and (b['a1'] == b['b1'] == b['c1']):
            self.winner = self.turn
        elif b['a2'] and (b['a2'] == b['b2'] == b['c2']):
            self.winner = self.turn
        elif b['a3'] and (b['a3'] == b['b3'] == b['c3']):
            self.winner = self.turn
        elif b['a1'] and (b['a1'] == b['a2'] == b['a3']):
            self.winner = self.turn
        elif b['b1'] and (b['b1'] == b['b2'] == b['b3']):
            self.winner = self.turn
        elif b['c1'] and (b['c1'] == b['c2'] == b['c3']):
            self.winner = self.turn
        elif b['a1'] and (b['a1'] == b['b2'] == b['c3']):
            self.winner = self.turn
        elif b['a3'] and (b['a3'] == b['b2'] == b['c1']):
            self.winner = self.turn
        if self.winner:
            Game.wins[self.winner] += 1

    def check_for_tie(self):
        if self.winner:
            return
        if None not in self.board.values():
            self.tie = True

    def print_record(self):
        print(f"Record — X: {Game.wins['X']} wins | O: {Game.wins['O']} wins")

    def play_again(self):
        answer = input("Would you like to play again? (yes/no): ").lower()
        if answer == 'yes':
            new_game = Game()
            new_game.play_game()
        else:
            print("Thanks for playing! Goodbye!")

game_instance = Game()
game_instance.play_game()
