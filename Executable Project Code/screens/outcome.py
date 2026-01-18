# this python file is for the outcome screen showing battle results and timeline status

# imports

# source: python tkinter documentation
# https://docs.python.org/3/library/tkinter.html
# source: pygame mixer music for audio control
# https://www.pygame.org/docs/ref/music.html
import tkinter as tk
import os
import pygame
from screens.base_screen import BaseScreen

# colour palette
BG_COLOUR = "#000000"
TEXT_COLOUR = "#ffffff"
VICTORY_COLOUR = "#00ff00"
DEFEAT_COLOUR = "#ff0000"
ALTERED_COLOUR = "#ffd700"
CANON_COLOUR = "#888888"
DIM_COLOUR = "#666666"


class OutcomeScreen(BaseScreen):
    # outcome after ending of battle
    
    def __init__(self, app):
        super().__init__(app)
        self.result = None
    
    # source: pygame mixer music stop
    # https://www.pygame.org/docs/ref/music.html#pygame.mixer.music.stop
    def show(self):
        self.clear_canvas()
        self.game.current_screen = "outcome"
        
        # get battle result
        self.result = self.game.get_battle_result()
        
        if not self.result:
            self.app.show_screen("main_menu")
            return
        
        # set background
        self.canvas.config(bg=BG_COLOUR)
        self.canvas.create_rectangle(0, 0, 1100, 650, fill=BG_COLOUR, outline="")
        
        # stop battle music but keep tracking of current_music
        pygame.mixer.music.stop()  
        
        # determine outcome type
        is_victory = self.result["winner"] == "player"
        is_canon = self.result["is_canon"]
        
        # create outcome display
        self.create_outcome_header(is_victory, is_canon)
        self.create_outcome_message()
        self.create_quote_section()
        self.create_buttons(is_victory)
        self.create_mute_button(position="right")
    
    # source: tkinter canvas create_text for styled text display
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/create_text.html
    def create_outcome_header(self, is_victory, is_canon):
        # main result text
        if is_victory:
            result_text = "VICTORY"
            result_colour = VICTORY_COLOUR
        else:
            result_text = "DEFEAT"
            result_colour = DEFEAT_COLOUR
        
        # large result text
        self.canvas.create_text(
            550, 100,
            text=result_text,
            font=("Courier New", 72, "bold"),
            fill=result_colour,
            anchor="center"
        )
        
        # timeline status
        if not is_canon:
            timeline_text = "—— TIMELINE ALTERED ——"
            timeline_colour = ALTERED_COLOUR
        else:
            timeline_text = "— Canon Kept —"
            timeline_colour = CANON_COLOUR
        
        self.canvas.create_text(
            550, 170,
            text=timeline_text,
            font=("Courier New", 18),
            fill=timeline_colour,
            anchor="center"
        )
        
        # movie title
        movie_title = self.game.selected_movie or "Unknown"
        self.canvas.create_text(
            550, 210,
            text=movie_title,
            font=("Courier New", 14),
            fill=DIM_COLOUR,
            anchor="center"
        )
    
    # source: tkinter canvas create_rectangle for drawing shapes
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/create_rectangle.html
    def create_outcome_message(self):
        # outcome message box
        box_x = 100
        box_y = 250
        box_width = 900
        box_height = 150
        
        # draw box border
        self.canvas.create_rectangle(
            box_x, box_y,
            box_x + box_width, box_y + box_height,
            fill="#0a0a0a",
            outline="#333333",
            width=2
        )
        
        # message text
        message = self.result["message"]
        wrapped_lines = self.wrap_text(message, 70)
        
        y_offset = box_y + 50
        for line in wrapped_lines:
            self.canvas.create_text(
                550, y_offset,
                text=line,
                font=("Courier New", 16),
                fill=TEXT_COLOUR,
                anchor="center"
            )
            y_offset += 30
    
    def create_quote_section(self):
        quote = self.result.get("quote")
        
        if quote:
            # quote box
            self.canvas.create_rectangle(
                150, 420,
                950, 490,
                fill="#050505",
                outline="#222222",
                width=1
            )
            
            # quote text
            self.canvas.create_text(
                550, 455,
                text=f'"{quote}"',
                font=("Courier New", 14, "italic"),
                fill="#999999",
                anchor="center"
            )
    
    def create_buttons(self, is_victory):
        button_y = 550
        
        # play again button
        self.create_outcome_button(
            "[ PLAY AGAIN ]",
            300, button_y,
            self.on_play_again
        )
        
        # main menu button
        self.create_outcome_button(
            "[ MAIN MENU ]",
            550, button_y,
            self.on_main_menu
        )
        
        # next movie button (only if victory and not last movie)
        if is_victory:
            movies = self.game.get_movie_list()
            current_index = movies.index(self.game.selected_movie) if self.game.selected_movie in movies else 0
            
            if current_index < len(movies) - 1:
                self.create_outcome_button(
                    "[ NEXT MOVIE ]",
                    800, button_y,
                    self.on_next_movie
                )
            else:
                self.create_outcome_button(
                    "[ THE END ]",
                    800, button_y,
                    self.show_final_ending
                )
    
    def create_outcome_button(self, text, x, y, command):
        btn = tk.Label(
            self.canvas,
            text=text,
            font=("Courier New", 14, "bold"),
            bg=BG_COLOUR,
            fg=TEXT_COLOUR,
            cursor="hand2",
            padx=15,
            pady=8
        )
        
        btn.bind("<Enter>", lambda e: btn.config(fg=VICTORY_COLOUR))
        btn.bind("<Leave>", lambda e: btn.config(fg=TEXT_COLOUR))
        btn.bind("<Button-1>", lambda e: command())
        
        self.canvas.create_window(x, y, window=btn, anchor="center")
    
    def on_play_again(self):
        self.sound.play_sfx("button_click")
        
        # reset player and battle, keep same movie
        self.game.player.reset()
        self.game.current_battle = None
        self.game.current_villain = None
        self.game.clear_loadout()
        
        self.app.show_screen("spell_loadout")
    
    def on_main_menu(self):
        self.sound.play_sfx("button_click")
        self.game.reset_for_new_battle()
        self.app.show_screen("main_menu")
    
    def on_next_movie(self):
        self.sound.play_sfx("button_click")
        
        movies = self.game.get_movie_list()
        current_index = movies.index(self.game.selected_movie) if self.game.selected_movie in movies else 0
        
        if current_index < len(movies) - 1:
            self.game.current_battle = None
            self.game.current_villain = None
            self.game.clear_loadout()
            
            next_movie = movies[current_index + 1]
            self.game.select_movie(next_movie)
            
            self.app.show_screen("villain_preview")
    
    def show_final_ending(self):
        self.sound.play_sfx("button_click")
        self.clear_canvas()
        
        self.canvas.config(bg="#000000")
        self.canvas.create_rectangle(0, 0, 1100, 650, fill="#000000", outline="")
        
        # congratulations
        self.canvas.create_text(
            550, 150,
            text="CONGRATULATIONS",
            font=("Courier New", 48, "bold"),
            fill=VICTORY_COLOUR,
            anchor="center"
        )
        
        self.canvas.create_text(
            550, 220,
            text="You have completed the Harry Potter saga!",
            font=("Courier New", 18),
            fill=TEXT_COLOUR,
            anchor="center"
        )
        
        # decorative line
        self.canvas.create_line(200, 270, 900, 270, fill="#333333", width=1)
        
        self.canvas.create_text(
            550, 320,
            text="The Dark Lord is vanquished.",
            font=("Courier New", 16),
            fill=DIM_COLOUR,
            anchor="center"
        )
        
        self.canvas.create_text(
            550, 360,
            text="Peace returns to the wizarding world.",
            font=("Courier New", 16),
            fill=DIM_COLOUR,
            anchor="center"
        )
        
        self.canvas.create_text(
            550, 400,
            text="The Boy Who Lived... triumphs.",
            font=("Courier New", 16),
            fill=DIM_COLOUR,
            anchor="center"
        )
        
        # decorative line
        self.canvas.create_line(200, 450, 900, 450, fill="#333333", width=1)
        
        # credits
        self.canvas.create_text(
            550, 500,
            text="Thank you for playing",
            font=("Courier New", 14, "italic"),
            fill="#666666",
            anchor="center"
        )
        
        self.canvas.create_text(
            550, 530,
            text="ALTERED FATE: A Harry Potter Duel Game",
            font=("Courier New", 12),
            fill="#555555",
            anchor="center"
        )
        
        # return button
        self.create_outcome_button(
            "[ RETURN TO MAIN MENU ]",
            550, 600,
            self.on_main_menu
        )
        
        self.create_mute_button(position="right")
    
    def wrap_text(self, text, max_chars):
        words = text.split()
        lines = []
        current_line = ""
        
        for word in words:
            if len(current_line) + len(word) + 1 <= max_chars:
                if current_line:
                    current_line += " " + word
                else:
                    current_line = word
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
        
        if current_line:
            lines.append(current_line)
        
        return lines
    
    def hide(self):
        super().hide()