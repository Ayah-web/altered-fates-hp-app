# this python file has the potion loadout selection screen for battle preparation

# imports

# source: python tkinter documentation
# https://docs.python.org/3/library/tkinter.html
# source: tkinter ttk themed widgets
# https://docs.python.org/3/library/tkinter.ttk.html
# source: tkinter messagebox for dialog popups
# https://docs.python.org/3/library/tkinter.messagebox.html
import tkinter as tk
from tkinter import ttk, messagebox
import os
from screens.base_screen import BaseScreen
from game_data import DIFFICULTY


# colour palette 
BG_COLOUR = "#0d0b16"
CARD_COLOUR = "#1a1825"
CARD_HOVER = "#2a2835"
TEXT_COLOUR = "#e0d0ff"
TITLE_COLOUR = "#9370DB"
LABEL_COLOUR = "#b0a0d0"
VALUE_COLOUR = "#d0c0f0"
SELECTED_COLOUR = "#2e7d32"
BUTTON_COLOUR = "#8B0000"
BUTTON_HOVER = "#a01010"
SCROLLBAR_BG = "#2a2835"
SCROLLBAR_TROUGH = "#1a1825"

# layout measurements
BACK_BTN_AREA = (30, 30, 100, 110)
SHELF_POS = (116, 265)
SHELF_SIZE = (870, 260)
DETAILS_Y = 545
BATTLE_BTN_X = 1070                  
BATTLE_BTN_Y = 620  


class PotionLoadoutScreen(BaseScreen):
    # screen for selecting potions 
    
    def __init__(self, app):
        # setup
        super().__init__(app)
        
        self.potion_cards = []
        self.selected_potion = None
        self.shelf_canvas = None
        self.shelf_frame = None
        self.max_potions = 2
    
    def show(self):
        # displays potion loadout screen
        self.clear_canvas()
        
        # reset state
        self.potion_cards = []
        self.selected_potion = None
        
        self.game.current_screen = "potion_loadout"
        
        # get max potions allowed for current difficulty
        difficulty = self.game.selected_difficulty
        self.max_potions = DIFFICULTY[difficulty]["player_potions"]
        
        # load background image
        bg_path = os.path.join(self.app.ASSETS_PATH, "images", "potion_cabinet_bg.png")
        self.load_background_image(bg_path)
        
        # build ui components
        self.create_back_button()
        self.create_header()
        self.create_potion_shelf()
        self.create_details_area()
        self.create_battle_button()
        
        self.create_mute_button(position="right")
        
        # keep menu music playing                                   
        if self.sound.current_music != "menu":                       
            self.sound.play_music("menu") 
    
    def create_back_button(self):
        # creates invisible clickable area over back arrow
        back_btn = self.canvas.create_rectangle(
            BACK_BTN_AREA[0], BACK_BTN_AREA[1],
            BACK_BTN_AREA[2], BACK_BTN_AREA[3],
            fill="",
            outline="",
            tags="back_button"
        )
        
        self.canvas.tag_raise("back_button")
        
        # bind click and hover events
        self.canvas.tag_bind(back_btn, "<Button-1>", lambda e: self.on_back_click())
        self.canvas.tag_bind(back_btn, "<Enter>", lambda e: self.canvas.config(cursor="hand2"))
        self.canvas.tag_bind(back_btn, "<Leave>", lambda e: self.canvas.config(cursor=""))
    
    # source: tkinter messagebox askyesnocancel for multi option dialogs
    # https://docs.python.org/3/library/tkinter.messagebox.html#tkinter.messagebox.askyesnocancel
    def on_back_click(self):
        # handles back button click with navigation options
        self.sound.play_sfx("button_click")
        
        # show dialog with navigation options
        result = messagebox.askyesnocancel(
            "Go Back",
            "Where would you like to go?\n\nYes = Spell Selection\nNo = Main Menu\nCancel = Stay here"
        )
        
        if result is True:
            # go back to spell selection
            self.game.selected_potions = []
            self.app.show_screen("spell_loadout")
        elif result is False:
            # go to main menu
            self.game.clear_loadout()
            self.app.show_screen("main_menu")
    
    def create_header(self):
        # creates header text showing selection count
        self.canvas.create_text(
            550, 235,
            text=f"Select Your Potions ({len(self.game.selected_potions)}/{self.max_potions})",
            font=("Georgia", 16, "bold"),
            fill=TITLE_COLOUR,
            tags="header"
        )
    
    def update_header(self):
        # refreshes header with current selection count
        self.canvas.delete("header")
        self.canvas.create_text(
            550, 235,
            text=f"Select Your Potions ({len(self.game.selected_potions)}/{self.max_potions})",
            font=("Georgia", 16, "bold"),
            fill=TITLE_COLOUR,
            tags="header"
        )
    
    # source: tkinter canvas with horizontal scrollbar for scrollable content
    # https://docs.python.org/3/library/tkinter.html#the-canvas-widget
    # source: ttk style for custom scrollbar styling
    # https://docs.python.org/3/library/tkinter.ttk.html#tkinter.ttk.Style
    # source: ttk scrollbar widget
    # https://docs.python.org/3/library/tkinter.ttk.html#scrollbar
    def create_potion_shelf(self):
        # creates horizontal scrollable shelf of potion cards
        
        shelf_outer = tk.Frame(self.canvas, bg=BG_COLOUR)
        
        # scrollable canvas for cards
        self.shelf_canvas = tk.Canvas(
            shelf_outer,
            width=SHELF_SIZE[0],
            height=SHELF_SIZE[1],
            bg=BG_COLOUR,
            highlightthickness=0
        )
        
        # custom scrollbar styling
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "PotionLoadout.Horizontal.TScrollbar",
            background=SCROLLBAR_BG,
            troughcolor=SCROLLBAR_TROUGH,
            arrowcolor=TEXT_COLOUR,
            bordercolor=BG_COLOUR
        )
        
        scrollbar = ttk.Scrollbar(
            shelf_outer,
            orient="horizontal",
            command=self.shelf_canvas.xview,
            style="PotionLoadout.Horizontal.TScrollbar"
        )
        
        self.shelf_frame = tk.Frame(self.shelf_canvas, bg=BG_COLOUR)
        
        # update scroll region when content changes
        self.shelf_frame.bind(
            "<Configure>",
            lambda e: self.shelf_canvas.configure(scrollregion=self.shelf_canvas.bbox("all"))
        )
        
        self.shelf_canvas.create_window((0, 0), window=self.shelf_frame, anchor="nw")
        self.shelf_canvas.configure(xscrollcommand=scrollbar.set)
        
        # mouse wheel scrolling
        self.shelf_canvas.bind("<Enter>", self._bind_mousewheel)
        self.shelf_canvas.bind("<Leave>", self._unbind_mousewheel)
        
        # add potion cards from game manager
        for potion in self.game.all_potions:
            self.create_potion_card(potion)
        
        self.shelf_canvas.pack(side="top", fill="both", expand=True)
        scrollbar.pack(side="bottom", fill="x")
        
        # place shelf on main canvas
        self.canvas.create_window(
            SHELF_POS[0], SHELF_POS[1],
            anchor="nw",
            window=shelf_outer,
            tags="potion_shelf"
        )
    
    # source: tkinter mousewheel event binding for horizontal scrolling
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/event-types.html
    # source: tkinter canvas xview_scroll for horizontal scroll movement
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/canvas-methods.html
    def _bind_mousewheel(self, event):
        self.shelf_canvas.bind_all("<MouseWheel>", self._on_mousewheel)
    
    def _unbind_mousewheel(self, event):
        self.shelf_canvas.unbind_all("<MouseWheel>")
    
    def _on_mousewheel(self, event):
        self.shelf_canvas.xview_scroll(int(-1 * (event.delta / 120)), "units")
    
    # source: tkinter frame with pack_propagate for fixed size card containers
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/pack.html
    # source: tkinter label widget for images and interactive buttons
    # https://docs.python.org/3/library/tkinter.html#the-label-widget
    # source: tkinter event binding for hover and click effects
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/event-types.html
    def create_potion_card(self, potion):
        # creates a single potion card on the shelf
        
        # check if potion is already selected
        is_selected = potion in self.game.selected_potions
        
        card = tk.Frame(
            self.shelf_frame,
            bg=SELECTED_COLOUR if is_selected else CARD_COLOUR,
            width=140,
            height=240,
            relief="raised",
            bd=2
        )
        
        card.pack(side="left", padx=10, pady=10)
        card.pack_propagate(False)
        
        # image container frame
        img_frame = tk.Frame(card, bg="#2a2835", width=100, height=100)
        img_frame.pack(pady=(15, 10))
        img_frame.pack_propagate(False)
        
        img_label = tk.Label(img_frame, bg="#2a2835")
        img_label.pack(expand=True, fill="both")
        
        # load image from api if available
        if potion.image:
            try:
                photo = self.images.load_from_url(potion.image, size=(100, 100))
                if photo:
                    img_label.config(image=photo)
                    img_label.image = photo
            except:
                pass
        
        # potion name label
        name_label = tk.Label(
            card,
            text=potion.name,
            font=("Georgia", 10),
            fg=TEXT_COLOUR,
            bg=SELECTED_COLOUR if is_selected else CARD_COLOUR,
            wraplength=120,
            justify="center"
        )
        name_label.pack(pady=(5, 10))
        
        # select/deselect button
        btn_text = "DESELECT" if is_selected else "SELECT"
        select_btn = tk.Label(
            card,
            text=btn_text,
            font=("Georgia", 10, "bold"),
            bg=BUTTON_COLOUR,
            fg="white",
            padx=15,
            pady=5,
            cursor="hand2",
            width=8
        )
        select_btn.pack(pady=(5, 15))
        
        # store card data for updates
        card_data = {
            'card': card,
            'name_label': name_label,
            'select_btn': select_btn,
            'img_frame': img_frame,
            'img_label': img_label,
            'potion': potion
        }
        self.potion_cards.append(card_data)
        
        # bind click event to toggle selection
        select_btn.bind("<Button-1>", lambda e, p=potion, c=card_data: self.toggle_potion(p, c))
        
        # bind click on card to show details
        card.bind("<Button-1>", lambda e, p=potion: self.show_potion_details(p))
        img_label.bind("<Button-1>", lambda e, p=potion: self.show_potion_details(p))
        name_label.bind("<Button-1>", lambda e, p=potion: self.show_potion_details(p))
        
        # hover effect functions
        def on_enter(e):
            # only apply hover if not selected
            if potion not in self.game.selected_potions:
                card.config(bg=CARD_HOVER)
                name_label.config(bg=CARD_HOVER, fg=TITLE_COLOUR)
                img_frame.config(bg="#3a3845")
                img_label.config(bg="#3a3845")
        
        def on_leave(e):
            # only reset if not selected
            if potion not in self.game.selected_potions:
                card.config(bg=CARD_COLOUR)
                name_label.config(bg=CARD_COLOUR, fg=TEXT_COLOUR)
                img_frame.config(bg="#2a2835")
                img_label.config(bg="#2a2835")
        
        # apply hover bindings
        card.bind("<Enter>", on_enter)
        card.bind("<Leave>", on_leave)
        
        # set cursor to hand on card elements
        card.config(cursor="hand2")
        img_label.config(cursor="hand2")
        name_label.config(cursor="hand2")
    
    # source: tkinter messagebox showwarning for user warnings
    # https://docs.python.org/3/library/tkinter.messagebox.html#tkinter.messagebox.showwarning
    # source: tkinter messagebox showerror for error dialogs
    # https://docs.python.org/3/library/tkinter.messagebox.html#tkinter.messagebox.showerror
    def toggle_potion(self, potion, card_data):
        # handles selecting or deselecting a potion
        self.sound.play_sfx("button_click")
        
        # check if potion is currently selected
        if potion in self.game.selected_potions:
            # deselect 
            self.game.remove_potion_from_loadout(potion)
            
            # update card appearance to unselected
            card_data['card'].config(bg=CARD_COLOUR)
            card_data['name_label'].config(bg=CARD_COLOUR, fg=TEXT_COLOUR)
            card_data['select_btn'].config(text="SELECT")
        else:
            # check if loadout is full
            if len(self.game.selected_potions) >= self.max_potions:
                # show warning if max potions reached
                messagebox.showwarning(
                    "Loadout Full",
                    f"You can only select {self.max_potions} potions.\nDeselect one first!"
                )
                return
            
            # add potion to loadout
            self.game.add_potion_to_loadout(potion)
            
            card_data['card'].config(bg=SELECTED_COLOUR)
            card_data['name_label'].config(bg=SELECTED_COLOUR)
            card_data['select_btn'].config(text="DESELECT")
        
        # refresh header and selected display
        self.update_header()
        self.update_selected_display()
    
    def create_details_area(self):
        # creates area below shelf for potion info and selection display
        
        # header for selected potions section
        self.canvas.create_text(
            150, DETAILS_Y,
            text="— Your Potions —",
            font=("Georgia", 12, "bold"),
            fill=TITLE_COLOUR,
            anchor="nw",
            tags="details_header"
        )
        
        # placeholder for potion details                           
        self.canvas.create_text(                                   
            500, DETAILS_Y,                                        
            text="Click a potion to see details",                  
            font=("Georgia", 10, "italic"),                        
            fill=LABEL_COLOUR,                                     
            anchor="nw",                                           
            tags="potion_details_placeholder"                      
        ) 
        
        self.update_selected_display()
    
    def update_selected_display(self):
        # refreshes the selected potions list
        
        # clear previous display
        self.canvas.delete("selected_display")
        
        x = 150
        y = DETAILS_Y + 25
        
        # check if any potions selected
        if not self.game.selected_potions:
            # show placeholder text
            self.canvas.create_text(
                x, y,
                text="No potions selected yet...",
                font=("Georgia", 10, "italic"),
                fill=LABEL_COLOUR,
                anchor="nw",
                tags="selected_display"
            )
        else:
            # list each selected potion with heal amount
            for i, potion in enumerate(self.game.selected_potions):
                self.canvas.create_text(
                    x, y,
                    text=f"{i+1}. {potion.name} (+{potion.heal_amount} HP)",
                    font=("Georgia", 10),
                    fill=VALUE_COLOUR,
                    anchor="nw",
                    tags="selected_display"
                )
                y += 20
    
    def show_potion_details(self, potion):
        # displays info about a potion
        self.sound.play_sfx("button_click")
        self.selected_potion = potion
        
        # clear previous details
        self.canvas.delete("potion_details_placeholder")
        self.canvas.delete("potion_details")
        
        x = 500
        y = DETAILS_Y
        
        # potion name header
        self.canvas.create_text(
            x, y,
            text=potion.name,
            font=("Georgia", 12, "bold"),
            fill=TITLE_COLOUR,
            anchor="nw",
            tags="potion_details"
        )
        y += 25
        
        # effect text with fallback
        details_text = f"Effect: {potion.effect or 'Unknown'}"
        self.canvas.create_text(
            x, y,
            text=details_text,
            font=("Georgia", 9),
            fill=VALUE_COLOUR,
            anchor="nw",
            tags="potion_details",
            width=400
        )
    
    def create_battle_button(self):
        # creates button to start battle
        
        # label styled as button
        battle_btn = tk.Label(
            self.canvas,
            text="BEGIN BATTLE",
            font=("Georgia", 12, "bold"),
            bg=BUTTON_COLOUR,
            fg="white",
            padx=20,
            pady=8,
            cursor="hand2"
        )
        
        # hover effect 
        battle_btn.bind("<Enter>", lambda e: battle_btn.config(bg=BUTTON_HOVER))
        battle_btn.bind("<Leave>", lambda e: battle_btn.config(bg=BUTTON_COLOUR))
        battle_btn.bind("<Button-1>", lambda e: self.start_battle())
        
        self.canvas.create_window(
            BATTLE_BTN_X, BATTLE_BTN_Y,
            window=battle_btn,
            anchor="se",
            tags="battle_button"
        )
    
    def start_battle(self):
        # validates loadout and starts battle
        
        # check if enough potions selected
        if len(self.game.selected_potions) < self.max_potions:
            # warn user to select more potions
            messagebox.showwarning(
                "Select More Potions",
                f"Please select {self.max_potions} potions before battle.\nCurrently selected: {len(self.game.selected_potions)}"
            )
            return
        
        self.sound.play_sfx("button_click")
        
        # verify full loadout is ready
        if not self.game.is_loadout_ready():
            messagebox.showerror(
                "Loadout Incomplete",
                "Your loadout is not complete. Please check your spell and potion selections."
            )
            return
        
        # debug output for testing
        print("=" * 50)
        print("STARTING BATTLE!")
        print(f"Movie: {self.game.selected_movie}")
        print(f"Difficulty: {self.game.selected_difficulty}")
        print(f"Spells: {[s.name for s in self.game.selected_spells]}")
        print(f"Potions: {[p.name for p in self.game.selected_potions]}")
        print("=" * 50)
        
        # navigate to battle screen
        self.app.show_screen("battle")
    
    def hide(self):
        # cleanup
        super().hide()
        
        try:
            self._unbind_mousewheel(None)
        except:
            pass
