# this python file is what users should run for the app

# imports

# source: python tkinter documentation
# https://docs.python.org/3/library/tkinter.html
import tkinter as tk
from PIL import Image, ImageTk
import os
from game_manager import GameManager
from sound_manager import SoundManager
from image_loader import ImageLoader
from screens import MainMenuScreen, SpellBookScreen, PotionCabinetScreen, MovieSelectScreen, VillainPreviewScreen, SpellLoadoutScreen, PotionLoadoutScreen, BattleScreen, OutcomeScreen, HowToPlayScreen

# constants
WINDOW_WIDTH = 1100
WINDOW_HEIGHT = 650

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_PATH = os.path.join(os.path.dirname(SCRIPT_DIR), "assets")

# main application

class HarryPotterDuels:
    # manages screens and shared resources
    
    def __init__(self):
        # window setup
        # source: tkinter documentation
        # https://docs.python.org/3/library/tkinter.html
        self.root = tk.Tk()
        self.root.title("Altered Fate: A Harry Potter Duel Game")
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.resizable(False, False)
        
        # set window icon                                          
        self.set_window_icon()  
        
        # store constants for screens to access
        self.WINDOW_WIDTH = WINDOW_WIDTH
        self.WINDOW_HEIGHT = WINDOW_HEIGHT
        self.ASSETS_PATH = ASSETS_PATH
        
        # managers
        self.game = GameManager()
        self.sound = SoundManager(os.path.join(ASSETS_PATH, "sounds"))
        self.images = ImageLoader(ASSETS_PATH)
        
        # main canvas (shared by all screens)
        # source: tkinter canvas widget
        # https://docs.python.org/3/library/tkinter.html#the-canvas-widget
        self.canvas = tk.Canvas(
            self.root,
            width=WINDOW_WIDTH,
            height=WINDOW_HEIGHT,
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)
        
        # initialize screens
        self.screens = {
            "main_menu": MainMenuScreen(self),
            "spell_book": SpellBookScreen(self),
            "potion_cabinet": PotionCabinetScreen(self),
            "movie_select": MovieSelectScreen(self),
            "villain_preview": VillainPreviewScreen(self),
            "spell_loadout": SpellLoadoutScreen(self),
            "potion_loadout": PotionLoadoutScreen(self),
            "battle": BattleScreen(self),
            "outcome": OutcomeScreen(self),
            "how_to_play": HowToPlayScreen(self)
        }
        
        self.current_screen = None
        
        # load game data from API
        print("=" * 50)
        print("LOADING HARRY POTTER DUELS")
        print("=" * 50)
        self.game.load_game_data()
        print("=" * 50)
        
        # start at main menu
        self.show_screen("main_menu")
    
    # source: tkinter photoimage for window icons
    # https://docs.python.org/3/library/tkinter.html#tkinter.PhotoImage    
    def set_window_icon(self):
        # sets the window icon (lightning bolt)
        icon_path = os.path.join(ASSETS_PATH, "images", "icon.png")
    
        if os.path.exists(icon_path):
            try:
                icon_image = Image.open(icon_path)
                icon = ImageTk.PhotoImage(icon_image)
                self.root.iconphoto(True, icon)
                self.icon = icon  
            except Exception as e:
                print(f"Could not load icon: {e}")
    
    def show_screen(self, screen_name):
        # switches to a different screen
        
        # hide current screen
        if self.current_screen:
            self.current_screen.hide()
        
        # show new screen
        if screen_name in self.screens:
            self.current_screen = self.screens[screen_name]
            self.current_screen.show()
        else:
            print(f"Screen not found: {screen_name}")
    
    # source: tkinter mainloop for event handling
    # https://docs.python.org/3/library/tkinter.html#tkinter.Tk.mainloop
    def run(self):
        # starts the application
        self.root.mainloop()


# run app
if __name__ == "__main__":
    app = HarryPotterDuels()
    app.run()