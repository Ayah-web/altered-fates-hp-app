# this python file has the instructions screen explaining game mechanics

# imports

# source: python tkinter documentation
# https://docs.python.org/3/library/tkinter.html
import tkinter as tk
import os
from screens.base_screen import BaseScreen

# colour palette
BG_COLOUR = "#000000"
TEXT_COLOUR = "#ffffff"
TITLE_COLOUR = "#ffd700"
SUBTITLE_COLOUR = "#00ff00"
DIM_COLOUR = "#888888"
HIGHLIGHT_COLOUR = "#ff6600"


class HowToPlayScreen(BaseScreen):
    # shows instructions and purpose of features of app
    def __init__(self, app):
        super().__init__(app)
        
        self.current_page = 0
        self.total_pages = 4
    
    def show(self):
        self.clear_canvas()
        self.game.current_screen = "how_to_play"
        self.current_page = 0
        
        # black background
        self.canvas.config(bg=BG_COLOUR)
        self.canvas.create_rectangle(0, 0, 1100, 650, fill=BG_COLOUR, outline="")
        
        # create ui
        self.create_back_button()
        self.create_mute_button(position="right")
        self.show_page()
        
        # keep menu music
        if self.sound.current_music != "menu":
            self.sound.play_music("menu")
    
    def create_back_button(self):
        back_btn = tk.Label(
            self.canvas,
            text="[ ← BACK ]",
            font=("Courier New", 12, "bold"),
            bg=BG_COLOUR,
            fg=TEXT_COLOUR,
            cursor="hand2",
            padx=10,
            pady=5
        )
        
        back_btn.bind("<Enter>", lambda e: back_btn.config(fg=SUBTITLE_COLOUR))
        back_btn.bind("<Leave>", lambda e: back_btn.config(fg=TEXT_COLOUR))
        back_btn.bind("<Button-1>", lambda e: self.go_back())
        
        self.canvas.create_window(30, 30, window=back_btn, anchor="nw")
    
    def go_back(self):
        self.sound.play_sfx("button_click")
        self.app.show_screen("main_menu")
    
    # source: tkinter canvas delete for clearing tagged items
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/canvas-methods.html
    def show_page(self):
        # clear previous content
        self.canvas.delete("page_content")
        
        # title
        self.canvas.create_text(
            550, 60,
            text="HOW TO PLAY",
            font=("Courier New", 36, "bold"),
            fill=TITLE_COLOUR,
            anchor="center",
            tags="page_content"
        )
        
        # page indicator
        self.canvas.create_text(
            550, 100,
            text=f"Page {self.current_page + 1} of {self.total_pages}",
            font=("Courier New", 12),
            fill=DIM_COLOUR,
            anchor="center",
            tags="page_content"
        )
        
        # show current page content
        if self.current_page == 0:
            self.show_main_menu_instructions()
        elif self.current_page == 1:
            self.show_duel_instructions()
        elif self.current_page == 2:
            self.show_battle_instructions()
        elif self.current_page == 3:
            self.show_timeline_instructions()
        
        # navigation buttons
        self.create_nav_buttons()
    
    # source: tkinter canvas create_text with anchor and width for text positioning
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/create_text.html
    def show_main_menu_instructions(self):
        y_start = 150
        
        # section title
        self.canvas.create_text(
            550, y_start,
            text="— MAIN MENU —",
            font=("Courier New", 20, "bold"),
            fill=SUBTITLE_COLOUR,
            anchor="center",
            tags="page_content"
        )
        
        instructions = [
            ("DUEL", "Start your journey through the Harry Potter movies.", "Battle villains from each film in turn-based combat."),
            ("SPELL BOOK", "Browse all available spells in the game.", "View spell details, damage, and accuracy stats."),
            ("POTION CABINET", "Browse all available potions.", "View potion effects and healing amounts."),
            ("HOW TO PLAY", "You are here! Learn how to play the game.", ""),
        ]
        
        y_pos = y_start + 50
        
        for title, desc1, desc2 in instructions:
            self.canvas.create_text(
                200, y_pos,
                text=f"[ {title} ]",
                font=("Courier New", 14, "bold"),
                fill=HIGHLIGHT_COLOUR,
                anchor="nw",
                tags="page_content"
            )
            
            self.canvas.create_text(
                200, y_pos + 25,
                text=desc1,
                font=("Courier New", 12),
                fill=TEXT_COLOUR,
                anchor="nw",
                tags="page_content"
            )
            
            if desc2:
                self.canvas.create_text(
                    200, y_pos + 45,
                    text=desc2,
                    font=("Courier New", 11),
                    fill=DIM_COLOUR,
                    anchor="nw",
                    tags="page_content"
                )
            
            y_pos += 90
    
    def show_duel_instructions(self):
        y_start = 150
        
        # section title
        self.canvas.create_text(
            550, y_start,
            text="— DUEL MODE —",
            font=("Courier New", 20, "bold"),
            fill=SUBTITLE_COLOUR,
            anchor="center",
            tags="page_content"
        )
        
        y_pos = y_start + 50
        
        steps = [
            ("1. SELECT A MOVIE", "Choose which Harry Potter movie to play.", "Each movie has a different villain and difficulty."),
            ("2. PREVIEW VILLAIN", "See the villain's stats: HP, damage, accuracy.", "Choose your difficulty: Easy, Medium, or Hard."),
            ("3. SELECT SPELLS", "Pick your combat spells based on difficulty.", "Easy: 5 spells | Medium: 4 spells | Hard: 3 spells"),
            ("4. SELECT POTIONS", "Pick healing potions to use during battle.", "Easy: 3 potions | Medium: 2 potions | Hard: 1 potion"),
            ("5. BATTLE!", "Fight the villain in turn-based combat.", "Use spells to attack, potions to heal."),
        ]
        
        for title, desc1, desc2 in steps:
            self.canvas.create_text(
                150, y_pos,
                text=title,
                font=("Courier New", 13, "bold"),
                fill=HIGHLIGHT_COLOUR,
                anchor="nw",
                tags="page_content"
            )
            
            self.canvas.create_text(
                150, y_pos + 22,
                text=desc1,
                font=("Courier New", 11),
                fill=TEXT_COLOUR,
                anchor="nw",
                tags="page_content"
            )
            
            self.canvas.create_text(
                150, y_pos + 40,
                text=desc2,
                font=("Courier New", 10),
                fill=DIM_COLOUR,
                anchor="nw",
                tags="page_content"
            )
            
            y_pos += 75
    
    def show_battle_instructions(self):
        y_start = 140
        
        # section title
        self.canvas.create_text(
            550, y_start,
            text="— BATTLE CONTROLS —",
            font=("Courier New", 20, "bold"),
            fill=SUBTITLE_COLOUR,
            anchor="center",
            tags="page_content"
        )
        
        # left column
        left_x = 200
        y_pos = y_start + 50
        
        self.canvas.create_text(
            left_x, y_pos,
            text="KEYBOARD:",
            font=("Courier New", 14, "bold"),
            fill=TEXT_COLOUR,
            anchor="nw",
            tags="page_content"
        )
        y_left = y_pos + 30
        
        keyboard = [
            ("1, 2, 3, 4", "Cast spell 1-4"),
            ("P1, P2", "Use potion 1-2"),
            ("Enter", "Confirm command"),
        ]
        
        for key, desc in keyboard:
            self.canvas.create_text(
                left_x, y_left,
                text=key,
                font=("Courier New", 11, "bold"),
                fill=HIGHLIGHT_COLOUR,
                anchor="nw",
                tags="page_content"
            )
            self.canvas.create_text(
                left_x + 120, y_left,
                text=desc,
                font=("Courier New", 11),
                fill=DIM_COLOUR,
                anchor="nw",
                tags="page_content"
            )
            y_left += 28
        
        # right column
        right_x = 600
        
        self.canvas.create_text(
            right_x, y_pos,
            text="MOUSE:",
            font=("Courier New", 14, "bold"),
            fill=TEXT_COLOUR,
            anchor="nw",
            tags="page_content"
        )
        y_right = y_pos + 30
        
        mouse = [
            ("Click spell", "Cast that spell"),
            ("Click potion", "Use that potion"),
            ("Click ▲ / ▼", "Scroll battle log"),
            ("Click [ ← ]", "Pause menu"),
        ]
        
        for action, desc in mouse:
            self.canvas.create_text(
                right_x, y_right,
                text=action,
                font=("Courier New", 11, "bold"),
                fill=HIGHLIGHT_COLOUR,
                anchor="nw",
                tags="page_content"
            )
            self.canvas.create_text(
                right_x + 140, y_right,
                text=desc,
                font=("Courier New", 11),
                fill=DIM_COLOUR,
                anchor="nw",
                tags="page_content"
            )
            y_right += 28
        
        # battle tips
        tips_y = 340
        
        self.canvas.create_text(
            550, tips_y,
            text="— BATTLE TIPS —",
            font=("Courier New", 14, "bold"),
            fill=TEXT_COLOUR,
            anchor="center",
            tags="page_content"
        )
        tips_y += 35
        
        tips = [
            "> Watch your HP - use potions before it's too late!",
            "> Curses deal more damage but have lower accuracy.",
            "> Charms are more reliable but deal less damage.",
            "> Patronus Charm is essential against Dementors!",
        ]
        
        for tip in tips:
            self.canvas.create_text(
                550, tips_y,
                text=tip,
                font=("Courier New", 11),
                fill=DIM_COLOUR,
                anchor="center",
                tags="page_content"
            )
            tips_y += 28
    
    def show_timeline_instructions(self):
        y_start = 150
        
        # section title
        self.canvas.create_text(
            550, y_start,
            text="— CANON VS ALTERED TIMELINE —",
            font=("Courier New", 20, "bold"),
            fill=SUBTITLE_COLOUR,
            anchor="center",
            tags="page_content"
        )
        
        y_pos = y_start + 50
        
        # explanation
        explanation = [
            "In the Harry Potter movies, some battles end in tragedy.",
            "In this game, YOU can change that fate!",
            "",
            "CANON OUTCOME: The result matches the movie.",
            "ALTERED TIMELINE: You changed history!",
        ]
        
        for line in explanation:
            colour = TEXT_COLOUR if line else DIM_COLOUR
            self.canvas.create_text(
                550, y_pos,
                text=line,
                font=("Courier New", 12),
                fill=colour,
                anchor="center",
                tags="page_content"
            )
            y_pos += 25
        
        y_pos += 20
        
        # examples
        self.canvas.create_text(
            150, y_pos,
            text="BATTLES YOU CAN CHANGE:",
            font=("Courier New", 14, "bold"),
            fill=HIGHLIGHT_COLOUR,
            anchor="nw",
            tags="page_content"
        )
        y_pos += 35
        
        alterable = [
            ("Order of Phoenix", "Defeat Bellatrix", "SAVE SIRIUS BLACK"),
            ("Half-Blood Prince", "Defeat Snape", "SAVE DUMBLEDORE"),
            ("Deathly Hallows 1", "Defeat Bellatrix", "SAVE DOBBY"),
        ]
        
        for movie, condition, result in alterable:
            self.canvas.create_text(
                170, y_pos,
                text=movie,
                font=("Courier New", 11),
                fill=TEXT_COLOUR,
                anchor="nw",
                tags="page_content"
            )
            self.canvas.create_text(
                420, y_pos,
                text=condition,
                font=("Courier New", 11),
                fill=DIM_COLOUR,
                anchor="nw",
                tags="page_content"
            )
            self.canvas.create_text(
                620, y_pos,
                text=f"→ {result}",
                font=("Courier New", 11, "bold"),
                fill=SUBTITLE_COLOUR,
                anchor="nw",
                tags="page_content"
            )
            y_pos += 30
        
        y_pos += 20
        
        # warning
        self.canvas.create_text(
            550, y_pos,
            text="But beware... losing a battle you should win",
            font=("Courier New", 12, "italic"),
            fill=DIM_COLOUR,
            anchor="center",
            tags="page_content"
        )
        y_pos += 25
        self.canvas.create_text(
            550, y_pos,
            text="also alters the timeline... for the worse.",
            font=("Courier New", 12, "italic"),
            fill="#ff4444",
            anchor="center",
            tags="page_content"
        )
    
    # source: tkinter label widget with event bindings for navigation buttons
    # https://docs.python.org/3/library/tkinter.html#the-label-widget
    def create_nav_buttons(self):
        button_y = 570
        
        # previous button
        if self.current_page > 0:
            prev_btn = tk.Label(
                self.canvas,
                text="[ ← PREVIOUS ]",
                font=("Courier New", 12, "bold"),
                bg=BG_COLOUR,
                fg=TEXT_COLOUR,
                cursor="hand2",
                padx=10,
                pady=5
            )
            prev_btn.bind("<Enter>", lambda e: prev_btn.config(fg=SUBTITLE_COLOUR))
            prev_btn.bind("<Leave>", lambda e: prev_btn.config(fg=TEXT_COLOUR))
            prev_btn.bind("<Button-1>", lambda e: self.prev_page())
            self.canvas.create_window(300, button_y, window=prev_btn, anchor="center", tags="page_content")
        
        # next button
        if self.current_page < self.total_pages - 1:
            next_btn = tk.Label(
                self.canvas,
                text="[ NEXT → ]",
                font=("Courier New", 12, "bold"),
                bg=BG_COLOUR,
                fg=TEXT_COLOUR,
                cursor="hand2",
                padx=10,
                pady=5
            )
            next_btn.bind("<Enter>", lambda e: next_btn.config(fg=SUBTITLE_COLOUR))
            next_btn.bind("<Leave>", lambda e: next_btn.config(fg=TEXT_COLOUR))
            next_btn.bind("<Button-1>", lambda e: self.next_page())
            self.canvas.create_window(800, button_y, window=next_btn, anchor="center", tags="page_content")
    
    def prev_page(self):
        self.sound.play_sfx("button_click")
        if self.current_page > 0:
            self.current_page -= 1
            self.show_page()
    
    def next_page(self):
        self.sound.play_sfx("button_click")
        if self.current_page < self.total_pages - 1:
            self.current_page += 1
            self.show_page()
    
    def hide(self):
        super().hide()