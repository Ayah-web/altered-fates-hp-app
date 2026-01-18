# this python file has the main menu screen

# imports
import os
from screens.base_screen import BaseScreen


class MainMenuScreen(BaseScreen):
    # main menu with animated background
    
    def show(self):
        # displays main menu
        
        self.clear_canvas()
        self.game.current_screen = "main_menu"
        
        # load and play main menu gif
        gif_path = os.path.join(self.app.ASSETS_PATH, "gifs", "main_menu_bg.gif")
        
        if self.load_gif(gif_path):
            self.play_gif(loop=True)
        
        # create invisible buttons over baked-in text
        # duel button
        self.create_invisible_button(65, 301, 73, 48, self.on_duel_click)
        # spell book button
        self.create_invisible_button(65, 373, 165, 48, self.on_spell_book_click)
        # potion cabinet button
        self.create_invisible_button(65, 445, 234, 48, self.on_potion_cabinet_click)
        # how to play button
        self.create_invisible_button(65, 517, 183, 48, self.on_how_to_play_click)
        
        # mute button on right side
        self.create_mute_button(position="right")
    
        # play menu music only if not already playing
        if self.sound.current_music != "menu":
            self.sound.play_music("menu")
    
    def on_duel_click(self):
        # handles duel button click
        self.sound.play_sfx("button_click")
        self.app.show_screen("movie_select")
    
    def on_spell_book_click(self):
        # handles spell book button click
        self.sound.play_sfx("button_click")
        self.app.show_screen("spell_book")
    
    def on_potion_cabinet_click(self):
        # handles potion cabinet button click
        self.sound.play_sfx("button_click")
        self.app.show_screen("potion_cabinet")
    
    def on_how_to_play_click(self):
        # handles how to play button click
        self.sound.play_sfx("button_click")
        self.app.show_screen("how_to_play")