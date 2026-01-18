# this python file has the villain preview screen before battle

# imports

# source: python tkinter documentation
# https://docs.python.org/3/library/tkinter.html
# source: tkinter messagebox for dialog popups
# https://docs.python.org/3/library/tkinter.messagebox.html
import tkinter as tk
from tkinter import messagebox
import os
from screens.base_screen import BaseScreen
from game_data import MOVIE_BATTLES, DIFFICULTY, DEMENTOR


# colour palette 
PAGE_COLOUR = "#f0e1b2"
HOVER_COLOUR = "#e0d1a2"
TEXT_COLOUR = "#4a3728"
TITLE_COLOUR = "#8B0000"
LABEL_COLOUR = "#5c4a3a"
VALUE_COLOUR = "#3a2a1a"
BUTTON_COLOUR = "#8B0000"
BUTTON_HOVER = "#a01010"

# layout measurements
BACK_BTN_AREA = (30, 30, 100, 110)

# left page
VILLAIN_IMAGE_POS = (273.2, 130)
VILLAIN_IMAGE_SIZE = (162, 195)
LEFT_PAGE_X = 184
LEFT_PAGE_WIDTH = 320

# right page
RIGHT_PAGE_X = 600
RIGHT_PAGE_Y = 145
RIGHT_PAGE_WIDTH = 320


class VillainPreviewScreen(BaseScreen):
    # setup
    def __init__(self, app):
        super().__init__(app)
        
        self.villain_data = None
        self.movie_data = None
        self.selected_difficulty = "medium"
        self.difficulty_buttons = {}
    
    def show(self):
        self.clear_canvas()
        self.difficulty_buttons = {}
        self.selected_difficulty = "medium"
        
        # set difficulty in game manager
        self.game.set_difficulty(self.selected_difficulty)
        
        self.game.current_screen = "villain_preview"
        
        # load background
        bg_path = os.path.join(self.app.ASSETS_PATH, "images", "spell_book_bg.png")
        self.load_background_image(bg_path)
        
        # get villain and movie data
        self.load_villain_data()
        
        # create ui elements
        self.create_back_button()
        self.create_left_page()
        self.create_right_page()
        
        self.create_mute_button(position="right")
        
        # keep menu music playing                                    
        if self.sound.current_music != "menu":                       
            self.sound.play_music("menu")  
    
    def load_villain_data(self):
        movie_title = self.game.selected_movie
        
        if not movie_title:
            print("Error: No movie selected")
            return
        
        self.movie_data = MOVIE_BATTLES.get(movie_title, {})
        villain_name = self.movie_data.get('villain', 'Unknown')
        
        if villain_name == "Dementor":
            self.villain_data = DEMENTOR.copy()
        else:
            self.villain_data = self.game.all_villains.get(villain_name, {})
        
        if not self.villain_data:
            self.villain_data = {'name': villain_name, 'display_name': villain_name}
    
    def create_back_button(self):
        back_btn = self.canvas.create_rectangle(
            BACK_BTN_AREA[0], BACK_BTN_AREA[1],
            BACK_BTN_AREA[2], BACK_BTN_AREA[3],
            fill="",
            outline="",
            tags="back_button"
        )
        
        self.canvas.tag_raise("back_button")
        self.canvas.tag_bind(back_btn, "<Button-1>", lambda e: self.on_back_click())
        self.canvas.tag_bind(back_btn, "<Enter>", lambda e: self.canvas.config(cursor="hand2"))
        self.canvas.tag_bind(back_btn, "<Leave>", lambda e: self.canvas.config(cursor=""))
    
    # source: tkinter messagebox askyesnocancel for multi option dialogs
    # https://docs.python.org/3/library/tkinter.messagebox.html#tkinter.messagebox.askyesnocancel
    def on_back_click(self):
        self.sound.play_sfx("button_click")
        
        # show choice dialog
        result = messagebox.askyesnocancel(
            "Go Back",
            "Where would you like to go?\n\nYes = Movie Selection\nNo = Main Menu\nCancel = Stay here"
        )
        
        if result is True:
            self.app.show_screen("movie_select")
        elif result is False:
            self.app.show_screen("main_menu")
        # if None (cancel), stay on current screen
    
    def create_left_page(self):
        # villain image
        self.create_villain_image()
        
        # villain name
        villain_name = self.villain_data.get('display_name', self.villain_data.get('name', 'Unknown'))
        name_y = VILLAIN_IMAGE_POS[1] + VILLAIN_IMAGE_SIZE[1] + 20
        
        self.canvas.create_text(
            LEFT_PAGE_X + LEFT_PAGE_WIDTH // 2,
            name_y,
            text=villain_name,
            font=("Georgia", 22, "bold"),
            fill=TITLE_COLOUR,
            anchor="n",
            tags="left_page",
            width=LEFT_PAGE_WIDTH
        )
        
        # movie title
        movie_title = self.game.selected_movie or "Unknown Movie"
        short_title = movie_title.replace("Harry Potter and the ", "")
        
        self.canvas.create_text(
            LEFT_PAGE_X + LEFT_PAGE_WIDTH // 2,
            name_y + 35,
            text=f"— {short_title} —",
            font=("Georgia", 11, "italic"),
            fill=LABEL_COLOUR,
            anchor="n",
            tags="left_page"
        )
        
        # stakes
        stakes = self.movie_data.get('stakes', '')
        description = self.movie_data.get('description', '')
        
        desc_y = name_y + 65
        
        if stakes:
            self.canvas.create_text(
                LEFT_PAGE_X + LEFT_PAGE_WIDTH // 2,
                desc_y,
                text=f"⚡ {stakes}",
                font=("Georgia", 11, "bold"),
                fill=TEXT_COLOUR,
                anchor="n",
                tags="left_page",
                width=LEFT_PAGE_WIDTH - 20
            )
            desc_y += 35
        
        if description:
            self.canvas.create_text(
                LEFT_PAGE_X + LEFT_PAGE_WIDTH // 2,
                desc_y,
                text=description,
                font=("Georgia", 10),
                fill=VALUE_COLOUR,
                anchor="n",
                tags="left_page",
                width=LEFT_PAGE_WIDTH - 20
            )
    
    def create_villain_image(self):
        image_frame = tk.Frame(
            self.canvas,
            bg=HOVER_COLOUR,
            width=int(VILLAIN_IMAGE_SIZE[0]),
            height=int(VILLAIN_IMAGE_SIZE[1]),
            relief="ridge",
            bd=2
        )
        image_frame.pack_propagate(False)
        
        self.canvas.create_window(
            VILLAIN_IMAGE_POS[0], VILLAIN_IMAGE_POS[1],
            window=image_frame,
            anchor="nw",
            tags="villain_image"
        )
        
        villain_name = self.villain_data.get('display_name', self.villain_data.get('name', 'Unknown'))
        image_url = self.villain_data.get('image')
        
        # check for local image in images folder
        safe_name = villain_name.lower().replace(' ', '_')
        local_image_path = os.path.join(self.app.ASSETS_PATH, "images", f"{safe_name}.png")
        
        image_loaded = False
        
        if os.path.exists(local_image_path):
            try:
                photo = self.images.load_image(
                    f"images/{safe_name}.png",
                    size=(int(VILLAIN_IMAGE_SIZE[0]) - 4, int(VILLAIN_IMAGE_SIZE[1]) - 4)
                )
                if photo:
                    img_label = tk.Label(image_frame, image=photo, bg=HOVER_COLOUR)
                    img_label.image = photo
                    img_label.pack(expand=True)
                    image_loaded = True
            except Exception as e:
                print(f"Failed to load local image: {e}")
        
        if not image_loaded and image_url:
            try:
                photo = self.images.load_from_url(
                    image_url,
                    size=(int(VILLAIN_IMAGE_SIZE[0]) - 4, int(VILLAIN_IMAGE_SIZE[1]) - 4)
                )
                if photo:
                    img_label = tk.Label(image_frame, image=photo, bg=HOVER_COLOUR)
                    img_label.image = photo
                    img_label.pack(expand=True)
                    image_loaded = True
            except Exception as e:
                print(f"Failed to load image from URL: {e}")
        
        if not image_loaded:
            placeholder = tk.Label(
                image_frame,
                text=f"[{villain_name}]",
                font=("Georgia", 10),
                fg=TEXT_COLOUR,
                bg=HOVER_COLOUR,
                wraplength=int(VILLAIN_IMAGE_SIZE[0]) - 10
            )
            placeholder.pack(expand=True)
    
    def create_right_page(self):
        current_y = RIGHT_PAGE_Y
        
        # stats header
        self.canvas.create_text(
            RIGHT_PAGE_X, current_y,
            text="— Villain Stats —",
            font=("Georgia", 16, "bold"),
            fill=TITLE_COLOUR,
            anchor="nw",
            tags="right_page"
        )
        current_y += 35
        
        # stats display position
        self.stats_start_y = current_y
        self.update_stats_display()
        
        # difficulty section
        current_y = self.stats_start_y + 100
        
        self.canvas.create_text(
            RIGHT_PAGE_X, current_y,
            text="— Select Difficulty —",
            font=("Georgia", 14, "bold"),
            fill=TITLE_COLOUR,
            anchor="nw",
            tags="right_page"
        )
        current_y += 30
        
        # difficulty buttons
        self.create_difficulty_buttons(current_y)
        
        # loadout button
        self.create_loadout_button()
    
    def update_stats_display(self):
        self.canvas.delete("stats_display")
        
        stats = self.game.get_villain_preview_stats()
        
        if not stats:
            stats = {
                "health": 100,
                "damage_min": 10,
                "damage_max": 25,
                "accuracy": 70
            }
        
        current_y = self.stats_start_y
        
        # health
        self.canvas.create_text(
            RIGHT_PAGE_X, current_y,
            text="Health:",
            font=("Georgia", 12, "bold"),
            fill=LABEL_COLOUR,
            anchor="nw",
            tags="stats_display"
        )
        self.canvas.create_text(
            RIGHT_PAGE_X + 100, current_y,
            text=f"{stats['health']} HP",
            font=("Georgia", 12),
            fill=VALUE_COLOUR,
            anchor="nw",
            tags="stats_display"
        )
        current_y += 25
        
        # damage
        self.canvas.create_text(
            RIGHT_PAGE_X, current_y,
            text="Damage:",
            font=("Georgia", 12, "bold"),
            fill=LABEL_COLOUR,
            anchor="nw",
            tags="stats_display"
        )
        self.canvas.create_text(
            RIGHT_PAGE_X + 100, current_y,
            text=f"{stats['damage_min']} - {stats['damage_max']}",
            font=("Georgia", 12),
            fill=VALUE_COLOUR,
            anchor="nw",
            tags="stats_display"
        )
        current_y += 25
        
        # accuracy
        self.canvas.create_text(
            RIGHT_PAGE_X, current_y,
            text="Accuracy:",
            font=("Georgia", 12, "bold"),
            fill=LABEL_COLOUR,
            anchor="nw",
            tags="stats_display"
        )
        self.canvas.create_text(
            RIGHT_PAGE_X + 100, current_y,
            text=f"{stats['accuracy']}%",
            font=("Georgia", 12),
            fill=VALUE_COLOUR,
            anchor="nw",
            tags="stats_display"
        )
    
    # source: tkinter label widget as styled button with event bindings
    # https://docs.python.org/3/library/tkinter.html#the-label-widget
    # source: tkinter event binding for hover effects
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/event-types.html
    def create_difficulty_buttons(self, start_y):
        difficulties = [
            ("easy", "EASY"),
            ("medium", "MEDIUM"),
            ("hard", "HARD")
        ]
        
        current_y = start_y
        
        for diff_key, diff_name in difficulties:
            is_selected = diff_key == self.selected_difficulty
            
            btn = tk.Label(
                self.canvas,
                text=diff_name,
                font=("Georgia", 11, "bold"),
                bg=BUTTON_COLOUR if is_selected else PAGE_COLOUR,
                fg="white" if is_selected else TEXT_COLOUR,
                padx=20,
                pady=5,
                cursor="hand2",
                width=8
            )
            
            btn.bind("<Button-1>", lambda e, d=diff_key: self.select_difficulty(d))
            btn.bind("<Enter>", lambda e, b=btn, d=diff_key: self.on_diff_hover(b, d, True))
            btn.bind("<Leave>", lambda e, b=btn, d=diff_key: self.on_diff_hover(b, d, False))
            
            self.canvas.create_window(
                RIGHT_PAGE_X, current_y,
                window=btn,
                anchor="nw",
                tags="difficulty_buttons"
            )
            
            self.difficulty_buttons[diff_key] = btn
            current_y += 35
    
    def on_diff_hover(self, btn, diff_key, entering):
        if diff_key == self.selected_difficulty:
            return
        
        if entering:
            btn.config(bg=HOVER_COLOUR)
        else:
            btn.config(bg=PAGE_COLOUR)
    
    def select_difficulty(self, difficulty):
        self.sound.play_sfx("button_click")
        
        self.selected_difficulty = difficulty
        self.game.set_difficulty(difficulty)
        
        for diff_key, btn in self.difficulty_buttons.items():
            if diff_key == difficulty:
                btn.config(bg=BUTTON_COLOUR, fg="white")
            else:
                btn.config(bg=PAGE_COLOUR, fg=TEXT_COLOUR)
        
        self.update_stats_display()
    
    def create_loadout_button(self):
        # creation of loadout button
        btn_y = RIGHT_PAGE_Y + 320
        
        loadout_btn = tk.Label(
            self.canvas,
            text="📜 LOADOUT",
            font=("Georgia", 12, "bold"),
            bg=BUTTON_COLOUR,
            fg="white",
            padx=20,
            pady=8,
            cursor="hand2"
        )
        
        loadout_btn.bind("<Enter>", lambda e: loadout_btn.config(bg=BUTTON_HOVER))
        loadout_btn.bind("<Leave>", lambda e: loadout_btn.config(bg=BUTTON_COLOUR))
        loadout_btn.bind("<Button-1>", lambda e: self.go_to_loadout())
        
        self.canvas.create_window(
            RIGHT_PAGE_X, btn_y,
            window=loadout_btn,
            anchor="nw",
            tags="loadout_button"
        )
    
    def go_to_loadout(self):
        self.sound.play_sfx("button_click")
        
        # clear any previous loadout
        self.game.clear_loadout()
        
        # go to spell selection
        self.app.show_screen("spell_loadout")
    
    def hide(self):
        # cleanup
        super().hide()