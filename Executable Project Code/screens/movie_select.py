# this python file is for the netflix-style movie selection screen before villain stats preview

# imports

# source: python tkinter documentation
# https://docs.python.org/3/library/tkinter.html
# source: tkinter ttk themed widgets
# https://docs.python.org/3/library/tkinter.ttk.html
# source: pygame mixer for audio
# https://www.pygame.org/docs/ref/mixer.html
import tkinter as tk
from tkinter import ttk
import os
import pygame
from screens.base_screen import BaseScreen
from api_handler import get_movies


# colour palette
BG_COLOUR = "#000000"
TEXT_COLOUR = "#ffffff"
TEXT_SECONDARY = "#aaaaaa"
NETFLIX_RED = "#e50914"
CARD_COLOUR = "#0a0a0a"
CARD_HOVER = "#1a1a1a"
CARD_SELECTED = "#2a2a2a"
SCROLLBAR_BG = "#1a1a1a"
SCROLLBAR_TROUGH = "#0a0a0a"

# layout measurements
BACK_BTN_SIZE = (69.7, 74.6)
BACK_BTN_POS = (10, 30)

MOVIE_LIST_SIZE = (392.4, 430.4)
MOVIE_LIST_POS = (88.6, 130)

DETAIL_PANEL_SIZE = (392.4, 430.4)
DETAIL_PANEL_POS = (620.2, 130)

# card dimensions
CARD_POSTER_SIZE = (80, 120)
CARD_HEIGHT = 130
CARD_PADDING = 8


class MovieSelectScreen(BaseScreen):
    # movie list and descriptions
    def __init__(self, app):
        super().__init__(app)
        
        self.movies = []
        self.selected_movie = None
        self.movie_cards = []
        self.poster_images = {}
        self.list_canvas = None
        self.scrollable_frame = None
        self.detail_widgets = []
        self.intro_sound_playing = False
    
    def show(self):
        # displays movie selection
        self.clear_canvas()
        self.selected_movie = None
        self.movie_cards = []
        self.poster_images = {}
        self.detail_widgets = []
        
        # check if should skip intro (already played once)
        if self.game.netflix_intro_played:
            self.show_selection()
            return
        
        self.game.current_screen = "movie_select_intro"
        
        # check if netflix intro gif exists
        gif_path = os.path.join(self.app.ASSETS_PATH, "gifs", "netflix_intro.gif")
        
        if os.path.exists(gif_path) and self.load_gif(gif_path):
            self.play_netflix_sound()
            self.play_gif(loop=False, on_complete=self.show_selection)
        else:
            self.show_selection()
            
        self.create_mute_button(position="right")
    
    def play_netflix_sound(self):
        # netflix intro sound handling
        self.sound.play_sfx("netflix")
        self.intro_sound_playing = True
    
    # source: pygame mixer music stop
    # https://www.pygame.org/docs/ref/music.html#pygame.mixer.music.stop
    def show_selection(self):
        self.clear_canvas()
        self.game.current_screen = "movie_select"
        self.game.netflix_intro_played = True  
        
        # stop intro sound if still playing
        if self.intro_sound_playing:
            pygame.mixer.music.stop()
            self.intro_sound_playing = False
        
        # load background image
        bg_path = os.path.join(self.app.ASSETS_PATH, "images", "movie_select_bg.png")
        self.load_background_image(bg_path)
        
        # load movies from api
        self.load_movies()
        
        # create ui elements
        self.create_back_button()
        self.create_movie_list()
        self.create_detail_panel()
        self.create_mute_button(position="right")
        
        # keep menu music playing
        if self.sound.current_music != "menu":
            self.sound.play_music("menu")
    
    def load_movies(self):
        self.movies = get_movies()
        
        if not self.movies:
            print("No movies loaded from API")
    
    def create_back_button(self):
        self.create_invisible_button(
            BACK_BTN_POS[0],
            BACK_BTN_POS[1],
            BACK_BTN_SIZE[0],
            BACK_BTN_SIZE[1],
            self.go_back
        )
    
    # source: tkinter canvas with scrollbar for scrollable content
    # https://docs.python.org/3/library/tkinter.html#the-canvas-widget
    # source: tkinter ttk style for custom widget styling
    # https://docs.python.org/3/library/tkinter.ttk.html#tkinter.ttk.Style
    def create_movie_list(self):
        # creates scrollable list of movie cards on left side
        list_frame = tk.Frame(self.canvas, bg=BG_COLOUR)
        self.canvas.create_window(
            MOVIE_LIST_POS[0], MOVIE_LIST_POS[1],
            window=list_frame, anchor="nw"
        )
        
        # canvas that allows scrolling
        self.list_canvas = tk.Canvas(
            list_frame,
            width=int(MOVIE_LIST_SIZE[0]) - 20,
            height=int(MOVIE_LIST_SIZE[1]),
            bg=BG_COLOUR,
            highlightthickness=0
        )
        
        # custom scrollbar styling
        # source: ttk style configuration for custom scrollbar appearance
        # https://docs.python.org/3/library/tkinter.ttk.html#tkinter.ttk.Style.configure
        # https://docs.python.org/3/library/tkinter.ttk.html#tkinter.ttk.Style.map
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "MovieSelect.Vertical.TScrollbar",
            background=SCROLLBAR_BG,
            troughcolor=SCROLLBAR_TROUGH,
            arrowcolor=TEXT_COLOUR,
            bordercolor=BG_COLOUR,
            lightcolor=SCROLLBAR_BG,
            darkcolor=SCROLLBAR_BG
        )
        style.map(
            "MovieSelect.Vertical.TScrollbar",
            background=[("pressed", NETFLIX_RED), ("active", CARD_HOVER)]
        )
        
        # source: ttk scrollbar widget
        # https://docs.python.org/3/library/tkinter.ttk.html#scrollbar
        scrollbar = ttk.Scrollbar(
            list_frame,
            orient="vertical",
            command=self.list_canvas.yview,
            style="MovieSelect.Vertical.TScrollbar"
        )
        
        # source: tkinter scrollable frame pattern using canvas
        # https://blog.teclado.com/tkinter-scrollable-frames/
        self.scrollable_frame = tk.Frame(self.list_canvas, bg=BG_COLOUR)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.list_canvas.configure(
                scrollregion=self.list_canvas.bbox("all")
            )
        )
        
        self.list_canvas.create_window(
            (0, 0),
            window=self.scrollable_frame,
            anchor="nw"
        )
        self.list_canvas.configure(yscrollcommand=scrollbar.set)
        
        self.list_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.list_canvas.bind("<Enter>", self._bind_mousewheel)
        self.list_canvas.bind("<Leave>", self._unbind_mousewheel)
        
        self.populate_movie_cards()
    
    # mouse scrolling for scrollbar
    # source: tkinter mousewheel binding for canvas scrolling
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/event-types.html
    def _bind_mousewheel(self, event):
        self.list_canvas.bind_all("<MouseWheel>", self._on_mousewheel)
    
    def _unbind_mousewheel(self, event):
        self.list_canvas.unbind_all("<MouseWheel>")
    
    def _on_mousewheel(self, event):
        self.list_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
    
    def populate_movie_cards(self):
        # creates a card for each movie in the list
        for i, movie in enumerate(self.movies):
            card = self.create_movie_card(movie, i)
            card.pack(fill="x", pady=4, padx=4)
            self.movie_cards.append(card)
    
    def create_movie_card(self, movie, index):
        # creates a single movie card with poster and info
        card_width = int(MOVIE_LIST_SIZE[0]) - 40
        
        card = tk.Frame(
            self.scrollable_frame,
            bg=CARD_COLOUR,
            width=card_width,
            height=CARD_HEIGHT,
            cursor="hand2"
        )
        card.pack_propagate(False)
        
        inner = tk.Frame(card, bg=CARD_COLOUR)
        inner.pack(fill="both", expand=True, padx=CARD_PADDING, pady=CARD_PADDING)
        
        poster_url = movie.get('poster')
        poster_label = tk.Label(
            inner,
            bg=CARD_COLOUR,
            width=CARD_POSTER_SIZE[0],
            height=CARD_POSTER_SIZE[1]
        )
        poster_label.pack(side="left", padx=(0, 10))
        
        # load poster from url if available
        if poster_url:
            poster_img = self.images.load_from_url(poster_url, size=CARD_POSTER_SIZE)
            if poster_img:
                poster_label.configure(image=poster_img)
                poster_label.image = poster_img
                # cache image to prevent garbage collection
                self.poster_images[movie.get('id')] = poster_img
        
        info_frame = tk.Frame(inner, bg=CARD_COLOUR)
        info_frame.pack(side="left", fill="both", expand=True)
        
        title = movie.get('title', 'Unknown')
        short_title = title.replace("Harry Potter and the ", "")
        
        # movie title
        title_label = tk.Label(
            info_frame,
            text=f"{index + 1}. {short_title}",
            font=("Georgia", 11, "bold"),
            bg=CARD_COLOUR,
            fg=TEXT_COLOUR,
            anchor="w",
            wraplength=card_width - CARD_POSTER_SIZE[0] - 40
        )
        title_label.pack(anchor="w")
        
        # release year
        release_date = movie.get('release_date', '')
        year = release_date[:4] if release_date else "N/A"
        
        year_label = tk.Label(
            info_frame,
            text=year,
            font=("Georgia", 9),
            bg=CARD_COLOUR,
            fg=TEXT_SECONDARY,
            anchor="w"
        )
        year_label.pack(anchor="w", pady=(2, 0))
        
        # get battle data for difficulty stars
        from game_data import MOVIE_BATTLES
        battle_data = MOVIE_BATTLES.get(title, {})
        difficulty = battle_data.get('difficulty', 0)
        
        # difficulty displayed as stars
        diff_text = "★" * difficulty + "☆" * (10 - difficulty)
        diff_label = tk.Label(
            info_frame,
            text=diff_text,
            font=("Georgia", 8),
            bg=CARD_COLOUR,
            fg=NETFLIX_RED,
            anchor="w"
        )
        diff_label.pack(anchor="w", pady=(2, 0))
        
        # villain name if battle exists
        villain = battle_data.get('villain', '')
        if villain:
            villain_label = tk.Label(
                info_frame,
                text=f"VS {villain}",
                font=("Georgia", 9, "italic"),
                bg=CARD_COLOUR,
                fg=TEXT_SECONDARY,
                anchor="w"
            )
            villain_label.pack(anchor="w", pady=(2, 0))
        else:
            villain_label = None
        
        # store references for hover effects
        card.title_label = title_label
        card.movie = movie
        
        text_widgets = [title_label, year_label, diff_label]
        if villain_label:
            text_widgets.append(villain_label)
        
        all_widgets = [card, inner, poster_label, info_frame] + text_widgets
        
        for widget in all_widgets:
            widget.bind("<Enter>", lambda e, c=card: self.on_card_hover(c, True))
            widget.bind("<Leave>", lambda e, c=card: self.on_card_hover(c, False))
            widget.bind("<Button-1>", lambda e, m=movie: self.on_movie_select(m))
        
        return card
    
    def on_card_hover(self, card, entering):
        # handles mouse hover effect on movie cards
        if card.movie == self.selected_movie:
            return
        
        if entering:
            card.title_label.config(fg=NETFLIX_RED)
            self.set_card_bg(card, CARD_HOVER)
        else:
            card.title_label.config(fg=TEXT_COLOUR)
            self.set_card_bg(card, CARD_COLOUR)
    
    def set_card_bg(self, card, colour):
        # sets background colour for card and all children
        card.configure(bg=colour)
        for child in card.winfo_children():
            try:
                child.configure(bg=colour)
            except:
                pass
            for subchild in child.winfo_children():
                try:
                    subchild.configure(bg=colour)
                except:
                    pass
                for subsubchild in subchild.winfo_children():
                    try:
                        subsubchild.configure(bg=colour)
                    except:
                        pass
    
    def on_movie_select(self, movie):
        # handles movie card click selection
        self.sound.play_sfx("button_click")
        self.selected_movie = movie
        
        for card in self.movie_cards:
            if card.movie == movie:
                self.set_card_bg(card, CARD_SELECTED)
                card.title_label.config(fg=NETFLIX_RED)
            else:
                self.set_card_bg(card, CARD_COLOUR)
                card.title_label.config(fg=TEXT_COLOUR)
        
        # show movie details in right panel
        self.update_detail_panel(movie)
    
    def create_detail_panel(self):
        # creates right side panel for movie details
        self.detail_frame = tk.Frame(
            self.canvas,
            bg=BG_COLOUR,
            width=int(DETAIL_PANEL_SIZE[0]),
            height=int(DETAIL_PANEL_SIZE[1])
        )
        self.detail_frame.pack_propagate(False)
        
        self.canvas.create_window(
            DETAIL_PANEL_POS[0], DETAIL_PANEL_POS[1],
            window=self.detail_frame, anchor="nw"
        )
        
        # placeholder text before movie is selected
        placeholder = tk.Label(
            self.detail_frame,
            text="← Select a movie\nto view details",
            font=("Georgia", 14),
            bg=BG_COLOUR,
            fg=TEXT_SECONDARY,
            justify="center"
        )
        placeholder.place(relx=0.5, rely=0.5, anchor="center")
        self.detail_widgets.append(placeholder)
    
    def update_detail_panel(self, movie):
        # updates right panel with selected movie details
        for widget in self.detail_widgets:
            widget.destroy()
        self.detail_widgets = []
        
        padding = 10
        panel_width = int(DETAIL_PANEL_SIZE[0])
        
        # load and display larger poster
        poster_url = movie.get('poster')
        poster_size = (120, 180)
        
        if poster_url:
            poster_img = self.images.load_from_url(poster_url, size=poster_size)
            if poster_img:
                poster_label = tk.Label(
                    self.detail_frame,
                    image=poster_img,
                    bg=BG_COLOUR
                )
                poster_label.image = poster_img
                poster_label.place(x=padding, y=padding)
                self.detail_widgets.append(poster_label)
        
        text_x = padding + poster_size[0] + 15
        text_width = panel_width - text_x - padding
        current_y = padding
        
        # movie title
        title = movie.get('title', 'Unknown')
        title_label = tk.Label(
            self.detail_frame,
            text=title,
            font=("Georgia", 11, "bold"),
            bg=BG_COLOUR,
            fg=TEXT_COLOUR,
            wraplength=text_width,
            justify="left",
            anchor="nw"
        )
        title_label.place(x=text_x, y=current_y)
        self.detail_widgets.append(title_label)
        current_y += 40
        
        # movie metadata year, runtime, rating
        info_parts = []
        if movie.get('release_date'):
            info_parts.append(movie['release_date'][:4])
        if movie.get('running_time'):
            info_parts.append(movie['running_time'])
        if movie.get('rating'):
            info_parts.append(movie['rating'])
        
        info_label = tk.Label(
            self.detail_frame,
            text=" • ".join(info_parts),
            font=("Georgia", 9),
            bg=BG_COLOUR,
            fg=TEXT_SECONDARY
        )
        info_label.place(x=text_x, y=current_y)
        self.detail_widgets.append(info_label)
        current_y += 25
        
        # get battle data for this movie
        from game_data import MOVIE_BATTLES
        battle_data = MOVIE_BATTLES.get(title, {})
        
        if battle_data:
            # villain name
            villain = battle_data.get('villain', 'Unknown')
            villain_label = tk.Label(
                self.detail_frame,
                text=f"VS {villain}",
                font=("Georgia", 10, "bold"),
                bg=BG_COLOUR,
                fg=NETFLIX_RED
            )
            villain_label.place(x=text_x, y=current_y)
            self.detail_widgets.append(villain_label)
            current_y += 22
            
            # difficulty stars
            difficulty = battle_data.get('difficulty', 0)
            diff_text = "★" * difficulty + "☆" * (10 - difficulty)
            diff_label = tk.Label(
                self.detail_frame,
                text=diff_text,
                font=("Georgia", 9),
                bg=BG_COLOUR,
                fg=NETFLIX_RED
            )
            diff_label.place(x=text_x, y=current_y)
            self.detail_widgets.append(diff_label)
        
        below_poster_y = padding + poster_size[1] + 15
        full_width = panel_width - padding * 2
        
        # battle stakes
        if battle_data:
            stakes = battle_data.get('stakes', '')
            if stakes:
                stakes_label = tk.Label(
                    self.detail_frame,
                    text=f"⚡ {stakes}",
                    font=("Georgia", 10, "bold"),
                    bg=BG_COLOUR,
                    fg=TEXT_COLOUR,
                    wraplength=full_width,
                    justify="left",
                    anchor="nw"
                )
                stakes_label.place(x=padding, y=below_poster_y)
                self.detail_widgets.append(stakes_label)
                below_poster_y += 30
            
            # battle description
            description = battle_data.get('description', '')
            if description:
                desc_label = tk.Label(
                    self.detail_frame,
                    text=description,
                    font=("Georgia", 10),
                    bg=BG_COLOUR,
                    fg=TEXT_SECONDARY,
                    wraplength=full_width,
                    justify="left",
                    anchor="nw"
                )
                desc_label.place(x=padding, y=below_poster_y)
                self.detail_widgets.append(desc_label)
                below_poster_y += 45
            
            # hint (if available) for special battles
            hint = battle_data.get('hint')
            if hint:
                hint_label = tk.Label(
                    self.detail_frame,
                    text=f"💡 {hint}",
                    font=("Georgia", 9, "italic"),
                    bg=BG_COLOUR,
                    fg="#ffd700",
                    wraplength=full_width,
                    justify="left",
                    anchor="nw"
                )
                hint_label.place(x=padding, y=below_poster_y)
                self.detail_widgets.append(hint_label)
        
        # select battle button 
        btn_y = int(DETAIL_PANEL_SIZE[1]) - 50
        select_btn = tk.Label(
            self.detail_frame,
            text="▶  SELECT BATTLE",
            font=("Georgia", 12, "bold"),
            bg=NETFLIX_RED,
            fg=TEXT_COLOUR,
            padx=20,
            pady=8,
            cursor="hand2"
        )
        
        # hover effects
        select_btn.place(x=padding, y=btn_y)
        select_btn.bind("<Enter>", lambda e: select_btn.config(bg="#ff2020"))
        select_btn.bind("<Leave>", lambda e: select_btn.config(bg=NETFLIX_RED))
        select_btn.bind("<Button-1>", lambda e: self.on_select_battle())
        self.detail_widgets.append(select_btn)
    
    def on_select_battle(self):
        # handles select battle button click
        if not self.selected_movie:
            return
        
        self.sound.play_sfx("button_click")
        
        title = self.selected_movie.get('title', '')
        if self.game.select_movie(title):
            self.app.show_screen("villain_preview")
        else:
            print(f"Error: Could not select movie '{title}'")
    
    def go_back(self):
        # returns to main menu
        self.sound.play_sfx("button_click")
        self.app.show_screen("main_menu")
    
    def hide(self):
        # cleanup when leaving screen
        super().hide()
        try:
            self._unbind_mousewheel(None)
        except:
            pass
        
        if self.intro_sound_playing:
            self.sound.stop_all_sfx() 
            self.intro_sound_playing = False