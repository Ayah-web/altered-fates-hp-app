# this python file has the potion cabinet screen with horizontal scroll, search and filter

# imports

# source: python tkinter documentation
# https://docs.python.org/3/library/tkinter.html
# source: tkinter ttk themed widgets
# https://docs.python.org/3/library/tkinter.ttk.html
import tkinter as tk
from tkinter import ttk
import os
from screens.base_screen import BaseScreen


# colour palette
BG_COLOUR = "#0d0b16"
CARD_COLOUR = "#1a1825"
CARD_HOVER = "#2a2835"
TEXT_COLOUR = "#e0d0ff"
TITLE_COLOUR = "#9370DB"
LABEL_COLOUR = "#b0a0d0"
VALUE_COLOUR = "#d0c0f0"
SCROLLBAR_BG = "#2a2835"
SCROLLBAR_TROUGH = "#1a1825"


class PotionCabinetScreen(BaseScreen):
    # potion cabinet with horizontal scrolling cards
    
    def __init__(self, app):
        super().__init__(app)
        
        self.potion_cards = []
        self.selected_potion = None
        self.filtered_potions = []
        
        # search/filter widgets
        self.search_var = None
        self.filter_var = None
        self.shelf_canvas = None
        self.shelf_frame = None
    
    def show(self):
        # displays potion cabinet screen
        
        self.clear_canvas()
        self.potion_cards = []
        self.selected_potion = None
        self.filtered_potions = self.game.all_potions.copy()
        
        self.game.current_screen = "potion_cabinet"
        
        # load background
        bg_path = os.path.join(self.app.ASSETS_PATH, "images", "potion_cabinet_bg.png")
        self.load_background_image(bg_path)
        
        # create search and filter
        self.create_search_filter()
        
        # create potion shelf
        self.create_potion_shelf()
        
        # create back button
        self.create_back_button()
        
        self.create_mute_button(position="right")
    
    # source: tkinter stringvar with trace for reactive search filtering
    # https://docs.python.org/3/library/tkinter.html#coupling-widget-variables
    # source: tkinter entry widget for text input
    # https://docs.python.org/3/library/tkinter.html#the-entry-widget
    # source: ttk combobox for dropdown selection
    # https://docs.python.org/3/library/tkinter.ttk.html#combobox
    def create_search_filter(self):
        # frame for search and filter above shelf
        
        search_frame = tk.Frame(self.canvas, bg=BG_COLOUR)
        
        # search label
        search_label = tk.Label(
            search_frame,
            text="Search:",
            font=("Georgia", 11),
            fg=TEXT_COLOUR,
            bg=BG_COLOUR
        )
        search_label.pack(side="left", padx=(0, 5))
        
        # search entry
        self.search_var = tk.StringVar()
        self.search_var.trace("w", lambda *args: self.apply_filters())
        
        search_entry = tk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=("Georgia", 11),
            width=20,
            bg="#1a1825",
            fg="#ffffff",
            insertbackground="#ffffff"
        )
        search_entry.pack(side="left", padx=(0, 20))
        
        # filter label
        filter_label = tk.Label(
            search_frame,
            text="Difficulty:",
            font=("Georgia", 11),
            fg=TEXT_COLOUR,
            bg=BG_COLOUR
        )
        filter_label.pack(side="left", padx=(0, 5))
        
        # filter dropdown
        self.filter_var = tk.StringVar(value="All")
        
        difficulties = ["All", "Beginner", "Moderate", "Advanced"]
        
        filter_dropdown = ttk.Combobox(
            search_frame,
            textvariable=self.filter_var,
            values=difficulties,
            state="readonly",
            width=12,
            font=("Georgia", 10)
        )
        filter_dropdown.pack(side="left")
        filter_dropdown.bind("<<ComboboxSelected>>", lambda e: self.apply_filters())
        
        # place above shelf area
        self.canvas.create_window(550, 220, window=search_frame, tags="search_filter")
    
    def apply_filters(self):
        # apply search and filter to potion list
        
        search_term = self.search_var.get().lower()
        difficulty = self.filter_var.get()
        
        self.filtered_potions = []
        
        for potion in self.game.all_potions:
            # check search
            if search_term and search_term not in potion.name.lower():
                continue
            
            # check difficulty filter
            if difficulty != "All":
                potion_difficulty = potion.difficulty.lower() if potion.difficulty else ""
                if difficulty.lower() not in potion_difficulty:
                    continue
            
            self.filtered_potions.append(potion)
        
        # refresh the shelf
        self.refresh_potion_shelf()
    
    def refresh_potion_shelf(self):
        # clear and rebuild potion cards
        
        for widget in self.shelf_frame.winfo_children():
            widget.destroy()
        
        self.potion_cards = []
        
        # add filtered potions
        for potion in self.filtered_potions:
            self.create_potion_card(self.shelf_frame, potion)
    
    def create_back_button(self):
        # clickable area over back arrow
        
        back_btn = self.canvas.create_rectangle(
            30, 30, 100, 110,
            fill="",
            outline="",
            tags="back_button"
        )
        
        self.canvas.tag_raise("back_button")
        self.canvas.tag_bind(back_btn, "<Button-1>", lambda e: self.on_back_click())
        self.canvas.tag_bind(back_btn, "<Enter>", lambda e: self.canvas.config(cursor="hand2"))
        self.canvas.tag_bind(back_btn, "<Leave>", lambda e: self.canvas.config(cursor=""))
    
    def on_back_click(self):
        # returns to main menu
        self.sound.play_sfx("button_click")
        self.app.show_screen("main_menu")
    
    # source: tkinter canvas with horizontal scrollbar for scrollable content
    # https://docs.python.org/3/library/tkinter.html#the-canvas-widget
    # source: ttk style for custom scrollbar styling
    # https://docs.python.org/3/library/tkinter.ttk.html#tkinter.ttk.Style
    # source: ttk scrollbar widget
    # https://docs.python.org/3/library/tkinter.ttk.html#scrollbar
    def create_potion_shelf(self):
        # creates horizontal scrolling shelf for potions
        
        shelf_outer = tk.Frame(self.canvas, bg=BG_COLOUR)
        
        # canvas for horizontal scrolling
        self.shelf_canvas = tk.Canvas(
            shelf_outer,
            width=850,
            height=180,
            bg=BG_COLOUR,
            highlightthickness=0
        )
        
        # custom styled horizontal scrollbar
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "PotionCabinet.Horizontal.TScrollbar",
            background=SCROLLBAR_BG,
            troughcolor=SCROLLBAR_TROUGH,
            arrowcolor=TEXT_COLOUR,
            bordercolor=BG_COLOUR,
            lightcolor=SCROLLBAR_BG,
            darkcolor=SCROLLBAR_BG
        )
        style.map(
            "PotionCabinet.Horizontal.TScrollbar",
            background=[("pressed", TITLE_COLOUR), ("active", CARD_HOVER)]
        )
        
        # horizontal scrollbar
        scrollbar = ttk.Scrollbar(
            shelf_outer,
            orient="horizontal",
            command=self.shelf_canvas.xview,
            style="PotionCabinet.Horizontal.TScrollbar"
        )
        
        # frame inside canvas for potion cards
        self.shelf_frame = tk.Frame(self.shelf_canvas, bg=BG_COLOUR)
        
        self.shelf_frame.bind(
            "<Configure>",
            lambda e: self.shelf_canvas.configure(scrollregion=self.shelf_canvas.bbox("all"))
        )
        
        self.shelf_canvas.create_window((0, 0), window=self.shelf_frame, anchor="nw")
        self.shelf_canvas.configure(xscrollcommand=scrollbar.set)
        
        # mousewheel horizontal scroll
        self.shelf_canvas.bind("<Enter>", self._bind_mousewheel)
        self.shelf_canvas.bind("<Leave>", self._unbind_mousewheel)
        
        # add potion cards
        for potion in self.filtered_potions:
            self.create_potion_card(self.shelf_frame, potion)
        
        self.shelf_canvas.pack(side="top", fill="both", expand=True)
        scrollbar.pack(side="bottom", fill="x")
        
        # place at position
        self.canvas.create_window(116, 266, anchor="nw", window=shelf_outer, tags="potion_shelf")
    
    # source: tkinter mousewheel event binding for horizontal scrolling
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/event-types.html
    # source: tkinter canvas xview_scroll for horizontal scroll movement
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/canvas-methods.html
    def _bind_mousewheel(self, event):
        # binds mousewheel for horizontal scroll
        self.shelf_canvas.bind_all("<MouseWheel>", self._on_mousewheel)
    
    def _unbind_mousewheel(self, event):
        # unbinds mousewheel
        self.shelf_canvas.unbind_all("<MouseWheel>")
    
    def _on_mousewheel(self, event):
        # horizontal scroll with mousewheel
        self.shelf_canvas.xview_scroll(int(-1 * (event.delta / 120)), "units")
    
    # source: tkinter frame with pack_propagate for fixed size card containers
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/pack.html
    # source: tkinter label widget for images and text
    # https://docs.python.org/3/library/tkinter.html#the-label-widget
    # source: tkinter event binding for hover effects
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/event-types.html
    def create_potion_card(self, parent, potion):
        # creates a single potion card
        
        card = tk.Frame(
            parent,
            bg=CARD_COLOUR,
            width=130,
            height=160,
            relief="raised",
            bd=2
        )
        card.pack(side="left", padx=10, pady=10)
        card.pack_propagate(False)
        
        # potion image placeholder
        img_label = tk.Label(
            card,
            bg="#2a2835",
            width=10,
            height=5
        )
        img_label.pack(pady=(10, 5))
        
        # load image from API if available
        if potion.image:
            try:
                photo = self.images.load_from_url(potion.image, size=(80, 80))
                if photo:
                    img_label.config(image=photo, width=80, height=80)
                    img_label.image = photo
            except:
                pass
        
        # potion name
        name_label = tk.Label(
            card,
            text=potion.name,
            font=("Georgia", 9),
            fg=TEXT_COLOUR,
            bg=CARD_COLOUR,
            wraplength=110,
            justify="center"
        )
        name_label.pack(pady=(5, 10))
        
        # click handlers
        card.bind("<Button-1>", lambda e, p=potion: self.show_potion_details(p))
        img_label.bind("<Button-1>", lambda e, p=potion: self.show_potion_details(p))
        name_label.bind("<Button-1>", lambda e, p=potion: self.show_potion_details(p))
        
        # hover effects
        def on_enter(e):
            card.config(bg=CARD_HOVER)
            name_label.config(bg=CARD_HOVER, fg=TITLE_COLOUR)
            img_label.config(bg="#3a3845")
        
        def on_leave(e):
            card.config(bg=CARD_COLOUR)
            name_label.config(bg=CARD_COLOUR, fg=TEXT_COLOUR)
            img_label.config(bg="#2a2835")
        
        card.bind("<Enter>", on_enter)
        card.bind("<Leave>", on_leave)
        
        # cursor
        card.config(cursor="hand2")
        img_label.config(cursor="hand2")
        name_label.config(cursor="hand2")
        
        self.potion_cards.append((card, potion))
    
    # source: tkinter canvas create_text for styled text display
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/create_text.html
    # source: tkinter canvas tag_raise for layer ordering
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/canvas-methods.html
    def show_potion_details(self, potion):
        # displays potion info below shelf
        
        self.sound.play_sfx("button_click")
        self.selected_potion = potion
        
        # clear previous details
        self.canvas.delete("potion_details")
        
        # details positioning (below shelf)
        x_start = 150
        y_start = 480
        max_width = 800
        
        # title
        self.canvas.create_text(
            x_start, y_start,
            text=potion.name,
            font=("Georgia", 18, "bold"),
            fill=TITLE_COLOUR,
            anchor="nw",
            tags="potion_details"
        )
        
        y_pos = y_start + 35
        
        # effect
        self.canvas.create_text(
            x_start, y_pos,
            text="Effect:",
            font=("Georgia", 12, "bold"),
            fill=LABEL_COLOUR,
            anchor="nw",
            tags="potion_details"
        )
        self.canvas.create_text(
            x_start + 70, y_pos,
            text=potion.effect or "Unknown",
            font=("Georgia", 12),
            fill=VALUE_COLOUR,
            anchor="nw",
            tags="potion_details",
            width=max_width - 100
        )
        y_pos += 30
        
        # difficulty
        self.canvas.create_text(
            x_start, y_pos,
            text="Difficulty:",
            font=("Georgia", 12, "bold"),
            fill=LABEL_COLOUR,
            anchor="nw",
            tags="potion_details"
        )
        self.canvas.create_text(
            x_start + 90, y_pos,
            text=potion.difficulty or "Unknown",
            font=("Georgia", 12),
            fill=VALUE_COLOUR,
            anchor="nw",
            tags="potion_details"
        )
        
        # heal amount (game stat)
        self.canvas.create_text(
            x_start + 300, y_pos,
            text="Heals:",
            font=("Georgia", 12, "bold"),
            fill=LABEL_COLOUR,
            anchor="nw",
            tags="potion_details"
        )
        self.canvas.create_text(
            x_start + 360, y_pos,
            text=f"{potion.heal_amount} HP",
            font=("Georgia", 12),
            fill=VALUE_COLOUR,
            anchor="nw",
            tags="potion_details"
        )
        
        # keep back button on top
        self.canvas.tag_raise("back_button")