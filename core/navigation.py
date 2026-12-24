
class Navigation:

    def __init__(self):
        self.current_screen = "HOME"
        self.selected_game = None

    def open_game(self, game):
        self.selected_game = game
        self.current_screen = "GAME"

    def open_wallet(self):
        self.current_screen = "WALLET"

    def go_home(self):
        self.current_screen = "HOME"
        self.selected_game = None