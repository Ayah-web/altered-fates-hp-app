# this python file has the spell loadout selection screen

# imports

# source: python tkinter documentation
# https://docs.python.org/3/library/tkinter.html
# source: tkinter ttk themed widgets
# https://docs.python.org/3/library/tkinter.ttk.html
# source: tkinter messagebox for dialog popups
# https://docs.python.org/3/library/tkinter.messagebox.htm
import tkinter as tk
from tkinter import ttk, messagebox
import os
from screens.base_screen import BaseScreen
from game_data import DIFFICULTY


# colour palette
PAGE_COLOUR = "#f0e1b2"
HOVER_COLOUR = "#e0d1a2"
TEXT_COLOUR = "#4a3728"
TITLE_COLOUR = "#8B0000"
LABEL_COLOUR = "#5c4a3a"
VALUE_COLOUR = "#3a2a1a"
SELECTED_COLOUR = "#2e7d32"
BUTTON_COLOUR = "#8B0000"
BUTTON_HOVER = "#a01010"
SCROLLBAR_BG = "#c9b896"
SCROLLBAR_TROUGH = "#d4c4a0"

# layout measurements
BACK_BTN_AREA = (30, 30, 100, 110)
LIST_POS = (184, 155)
LIST_SIZE = (320, 420)
DETAILS_X = 600
DETAILS_Y = 145
DETAILS_WIDTH = 320


class SpellLoadoutScreen(BaseScreen):
    # spell list, option to select/deselect for loadout
    
    def __init__(self, app):
        super().__init__(app)
        
        self.spell_rows = []
        self.loadout_labels = []
        self.selected_spell_for_info = None
        self.info_widgets = []
        self.counter_label = None
    
    def show(self):
        self.clear_canvas()
        self.spell_rows = []
        self.loadout_labels = []
        self.info_widgets = []
        self.selected_spell_for_info = None
        
        self.game.current_screen = "spell_loadout"
        
        # clear any previous spell selection
        self.game.clear_loadout()
        
        # get max spells based on difficulty
        difficulty = self.game.selected_difficulty
        self.max_spells = DIFFICULTY[difficulty]["player_spells"]
        
        # load background
        bg_path = os.path.join(self.app.ASSETS_PATH, "images", "spell_book_bg.png")
        self.load_background_image(bg_path)
        
        # create ui elements
        self.create_back_button()
        self.create_header()
        self.create_spell_list()
        self.create_selected_display()
        self.create_spell_info_area()
        self.create_next_button()
        self.create_mute_button(position="right")
        
        # keep menu music playing
        if self.sound.current_music != "menu":
            self.sound.play_music("menu")
    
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
        
        result = messagebox.askyesnocancel(
            "Go Back",
            "Where would you like to go?\n\nYes = Movie Selection\nNo = Main Menu\nCancel = Stay here"
        )
        
        if result is True:
            self.game.clear_loadout()
            self.app.show_screen("movie_select")
        elif result is False:
            self.game.clear_loadout()
            self.app.show_screen("main_menu")
    
    def create_header(self):
        # title on left page
        self.header_text = self.canvas.create_text(
            LIST_POS[0],
            LIST_POS[1] - 20,
            text=f"Select Your Spells ({len(self.game.selected_spells)}/{self.max_spells})",
            font=("Georgia", 14, "bold"),
            fill=TITLE_COLOUR,
            anchor="nw",
            tags="header"
        )
    
    # source: tkinter canvas itemconfig for updating existing canvas items
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/canvas-methods.html
    def update_counter(self):
        self.canvas.itemconfig(
            self.header_text,
            text=f"Select Your Spells ({len(self.game.selected_spells)}/{self.max_spells})"
        )
    
    # source: tkinter canvas with scrollbar for scrollable content
    # https://docs.python.org/3/library/tkinter.html#the-canvas-widget
    # source: ttk style for custom scrollbar styling
    # https://docs.python.org/3/library/tkinter.ttk.html#tkinter.ttk.Style
    def create_spell_list(self):
        list_frame = tk.Frame(self.canvas, bg=PAGE_COLOUR)
        
        self.list_canvas = tk.Canvas(
            list_frame,
            width=LIST_SIZE[0],
            height=LIST_SIZE[1],
            bg=PAGE_COLOUR,
            highlightthickness=0
        )
        
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "SpellLoadout.Vertical.TScrollbar",
            background=SCROLLBAR_BG,
            troughcolor=SCROLLBAR_TROUGH,
            arrowcolor=TEXT_COLOUR,
            bordercolor=PAGE_COLOUR,
            lightcolor=SCROLLBAR_BG,
            darkcolor=SCROLLBAR_BG
        )
        
        scrollbar = ttk.Scrollbar(
            list_frame,
            orient="vertical",
            command=self.list_canvas.yview,
            style="SpellLoadout.Vertical.TScrollbar"
        )
        
        self.scrollable_frame = tk.Frame(self.list_canvas, bg=PAGE_COLOUR)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.list_canvas.configure(scrollregion=self.list_canvas.bbox("all"))
        )
        
        self.list_canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.list_canvas.configure(yscrollcommand=scrollbar.set)
        
        self.list_canvas.bind("<Enter>", self._bind_mousewheel)
        self.list_canvas.bind("<Leave>", self._unbind_mousewheel)
        
        # add spells
        for spell in self.game.all_spells:
            self.create_spell_row(spell)
        
        self.list_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.canvas.create_window(LIST_POS[0], LIST_POS[1], anchor="nw", window=list_frame)
    
    # binding mousewheel for scrolling
    # source: tkinter mousewheel event binding for scroll functionality
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/event-types.html
    def _bind_mousewheel(self, event):
        self.list_canvas.bind_all("<MouseWheel>", self._on_mousewheel)
    
    def _unbind_mousewheel(self, event):
        self.list_canvas.unbind_all("<MouseWheel>")
    
    def _on_mousewheel(self, event):
        self.list_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
    
    # source: tkinter label widget with event bindings for interactive buttons
    # https://docs.python.org/3/library/tkinter.html#the-label-widget
    # source: tkinter event binding for click and hover effects
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/event-types.html
    def create_spell_row(self, spell):
        # creates a single row for a spell in the list
        is_selected = spell in self.game.selected_spells
        
        row_frame = tk.Frame(self.scrollable_frame, bg=PAGE_COLOUR, pady=3)
        row_frame.pack(fill="x", padx=5)
        
        # spell name
        name_label = tk.Label(
            row_frame,
            text=spell.name,
            font=("Georgia", 11),
            fg=SELECTED_COLOUR if is_selected else TEXT_COLOUR,
            bg=PAGE_COLOUR,
            anchor="w",
            width=20
        )
        name_label.pack(side="left", padx=(5, 10))
        
        # select/deselect button
        btn_text = "DESELECT" if is_selected else "SELECT"
        btn_colour = SELECTED_COLOUR if is_selected else BUTTON_COLOUR
        
        select_btn = tk.Label(
            row_frame,
            text=btn_text,
            font=("Georgia", 9, "bold"),
            bg=btn_colour,
            fg="white",
            padx=8,
            pady=2,
            cursor="hand2"
        )
        select_btn.pack(side="right", padx=5)
        
        # store references
        row_data = {
            'frame': row_frame,
            'name_label': name_label,
            'select_btn': select_btn,
            'spell': spell
        }
        self.spell_rows.append(row_data)
        
        # bindings
        select_btn.bind("<Button-1>", lambda e, s=spell, r=row_data: self.toggle_spell(s, r))
        name_label.bind("<Button-1>", lambda e, s=spell: self.show_spell_details(s))
        
        # hover for name
        name_label.bind("<Enter>", lambda e: name_label.config(fg=TITLE_COLOUR, cursor="hand2"))
        name_label.bind("<Leave>", lambda e, s=spell: name_label.config(
            fg=SELECTED_COLOUR if s in self.game.selected_spells else TEXT_COLOUR,
            cursor=""
        ))
    
    # source: tkinter messagebox showwarning for user warnings
    # https://docs.python.org/3/library/tkinter.messagebox.html#tkinter.messagebox.showwarning
    def toggle_spell(self, spell, row_data):
        # handles selecting or deselecting a spell
        self.sound.play_sfx("button_click")
        
        # check if spell is currently selected
        if spell in self.game.selected_spells:
            # deselect
            self.game.remove_spell_from_loadout(spell)
            row_data['select_btn'].config(text="SELECT", bg=BUTTON_COLOUR)
            row_data['name_label'].config(fg=TEXT_COLOUR)
        else:
            # select
            if len(self.game.selected_spells) >= self.max_spells:
                # show warning if max spells reached
                messagebox.showwarning(
                    "Loadout Full",
                    f"You can only select {self.max_spells} spells.\nDeselect one first!"
                )
                return
            
            self.game.add_spell_to_loadout(spell)
            row_data['select_btn'].config(text="DESELECT", bg=SELECTED_COLOUR)
            row_data['name_label'].config(fg=SELECTED_COLOUR)
        
        self.update_counter()
        self.update_selected_display()
    
    def create_selected_display(self):
        # creates the right page loadout section
        self.canvas.create_text(
            DETAILS_X, DETAILS_Y,
            text="— Your Loadout —",
            font=("Georgia", 16, "bold"),
            fill=TITLE_COLOUR,
            anchor="nw",
            tags="selected_header"
        )
        
        self.update_selected_display()
    
    def update_selected_display(self):
        # refreshes the loadout list on right page
        self.canvas.delete("loadout_list")
        
        y = DETAILS_Y + 40
        
        # check if any spells selected
        if not self.game.selected_spells:
            self.canvas.create_text(
                DETAILS_X, y,
                text="No spells selected yet...",
                font=("Georgia", 11, "italic"),
                fill=LABEL_COLOUR,
                anchor="nw",
                tags="loadout_list"
            )
        else:
            for i, spell in enumerate(self.game.selected_spells):
                self.canvas.create_text(
                    DETAILS_X, y,
                    text=f"{i+1}. {spell.name}",
                    font=("Georgia", 11),
                    fill=VALUE_COLOUR,
                    anchor="nw",
                    tags="loadout_list"
                )
                y += 25
                
    def create_spell_info_area(self):                              
     # creates the spell info section header (separate from loadout)
        info_y = DETAILS_Y + 180
    
        self.canvas.create_text(
            DETAILS_X, info_y,
            text="— Spell Info —",
            font=("Georgia", 14, "bold"),
            fill=TITLE_COLOUR,
            anchor="nw",
            tags="spell_info_header"
        )
    
        # show placeholder initially
        self.canvas.create_text(
            DETAILS_X, info_y + 30,
            text="Click a spell name to see details",
            font=("Georgia", 10, "italic"),
            fill=LABEL_COLOUR,
            anchor="nw",
            tags="spell_info_placeholder"
        )
    
    # source: tkinter canvas create_text for styled text display
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/create_text.html
    def show_spell_details(self, spell):
        # displays info about a spell on right page
        self.sound.play_sfx("page_turn")
        self.selected_spell_for_info = spell
        
        self.canvas.delete("spell_info_placeholder")
        self.canvas.delete("spell_details")
        
        y = DETAILS_Y + 210
        
        # spell name
        self.canvas.create_text(
            DETAILS_X, y,
            text=spell.name,
            font=("Georgia", 14, "bold"),
            fill=TITLE_COLOUR,
            anchor="nw",
            tags="spell_details",
            width=DETAILS_WIDTH
        )
        y += 30
        
        # category
        self.canvas.create_text(
            DETAILS_X, y,
            text=f"Category: {spell.category or 'Unknown'}",
            font=("Georgia", 10),
            fill=VALUE_COLOUR,
            anchor="nw",
            tags="spell_details"
        )
        y += 22
        
        # damage
        self.canvas.create_text(
            DETAILS_X, y,
            text=f"Damage: {spell.damage_min} - {spell.damage_max}",
            font=("Georgia", 10),
            fill=VALUE_COLOUR,
            anchor="nw",
            tags="spell_details"
        )
        y += 22
        
        # accuracy
        self.canvas.create_text(
            DETAILS_X, y,
            text=f"Accuracy: {spell.hit_chance}%",
            font=("Georgia", 10),
            fill=VALUE_COLOUR,
            anchor="nw",
            tags="spell_details"
        )
    
    def create_next_button(self):
        # creates button to proceed to potion selection
        btn_y = DETAILS_Y + 380
        
        next_btn = tk.Label(
            self.canvas,
            text="POTIONS →",
            font=("Georgia", 12, "bold"),
            bg=BUTTON_COLOUR,
            fg="white",
            padx=20,
            pady=8,
            cursor="hand2"
        )
        
        # hover effect
        next_btn.bind("<Enter>", lambda e: next_btn.config(bg=BUTTON_HOVER))
        next_btn.bind("<Leave>", lambda e: next_btn.config(bg=BUTTON_COLOUR))
        next_btn.bind("<Button-1>", lambda e: self.go_to_potions())
        
        self.canvas.create_window(
            DETAILS_X, btn_y,
            window=next_btn,
            anchor="nw",
            tags="next_button"
        )
    
    def go_to_potions(self):
        # validates loadout and navigates to potion selection
        
        # check if enough spells selected
        if len(self.game.selected_spells) < self.max_spells:
            # warn user to select more spells
            messagebox.showwarning(
                "Select More Spells",
                f"Please select {self.max_spells} spells before continuing.\nCurrently selected: {len(self.game.selected_spells)}"
            )
            return
        
        self.sound.play_sfx("button_click")
        self.app.show_screen("potion_loadout")
    
    def hide(self):
        # cleanup when leaving screen
        super().hide()
        try:
            self._unbind_mousewheel(None)
        except:
            pass