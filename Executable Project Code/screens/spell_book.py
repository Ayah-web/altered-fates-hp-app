# this python file has spell book screen with spell list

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
PAGE_COLOUR = "#f0e1b2"
HOVER_COLOUR = "#e0d1a2"
TEXT_COLOUR = "#4a3728"
TITLE_COLOUR = "#8B0000"
LABEL_COLOUR = "#5c4a3a"
VALUE_COLOUR = "#3a2a1a"
SCROLLBAR_BG = "#c9b896"
SCROLLBAR_TROUGH = "#d4c4a0"


class SpellBookScreen(BaseScreen):
    # spell book with spell list and descriptions
    
    def __init__(self, app):
        super().__init__(app)
        
        self.spell_image_labels = []
        self.selected_spell = None
        self.list_canvas = None
        self.scrollable_frame = None
        self.filtered_spells = []
        self.search_var = None
        self.filter_var = None
        self.spell_labels = []
        self.placeholder_shown = True
    
    def show(self):
        # displays spell book (with transition if coming from menu)
        
        self.clear_canvas()
        self.spell_image_labels = []
        self.spell_labels = []
        self.selected_spell = None
        self.filtered_spells = self.game.all_spells.copy()
        
        # play opening animation
        self.game.current_screen = "spell_book_transition"
        gif_path = os.path.join(self.app.ASSETS_PATH, "gifs", "book_opening.gif")
        
        if self.load_gif(gif_path):
            self.play_gif(loop=False, on_complete=self.show_book)
        else:
            self.show_book()
    
    def show_book(self):
        # displays the actual spell book content
        
        self.clear_canvas()
        self.spell_labels = []
        self.placeholder_shown = True
        self.game.current_screen = "spell_book"
        
        # load static background
        bg_path = os.path.join(self.app.ASSETS_PATH, "images", "spell_book_bg.png")
        self.load_background_image(bg_path)
        
        self.create_search_filter()
        # create spell list first
        self.create_spell_list()
        # create back button after other elements so it's on top
        self.create_back_button()
        self.create_mute_button(position="right")
        
        # keep menu music playing
        if self.sound.current_music != "menu":
            self.sound.play_music("menu")
            
    def create_details_placeholder(self):
        # creates placeholder text on right page
        self.canvas.create_text(
            760, 350,
            text="Click a spell to view details",
            font=("Georgia", 14, "italic"),
            fill=LABEL_COLOUR,
            anchor="center",
            tags="details_placeholder"
        )     
    
    def create_back_button(self):
        #  places clickable invisible area on baked-in arrow back button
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
    
    # source: tkinter stringvar with trace for reactive search filtering
    # https://docs.python.org/3/library/tkinter.html#coupling-widget-variables
    # source: tkinter entry widget for text input
    # https://docs.python.org/3/library/tkinter.html#the-entry-widget
    # source: ttk combobox for dropdown selection
    # https://docs.python.org/3/library/tkinter.ttk.html#combobox    
    def create_search_filter(self):
    # search and filter controls on left page above spell list
    
        search_frame = tk.Frame(self.canvas, bg=PAGE_COLOUR)
        self.canvas.create_window(184, 95, window=search_frame, anchor="nw")
        
        # search label
        search_label = tk.Label(
            search_frame,
            text="Search:",
            font=("Georgia", 10),
            bg=PAGE_COLOUR,
            fg=TEXT_COLOUR
        )
        search_label.pack(side="left", padx=(0, 5))
    
        # search entry
        self.search_var = tk.StringVar()
        self.search_var.trace("w", lambda *args: self.apply_filters())
    
        search_entry = tk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=("Georgia", 10),
            width=12,
            bg="#ffffff",
            fg=TEXT_COLOUR,
            relief="solid",
            bd=1
        )
        search_entry.pack(side="left", padx=(0, 15))
    
        # filter label
        filter_label = tk.Label(
            search_frame,
            text="Category:",
            font=("Georgia", 10),
            bg=PAGE_COLOUR,
            fg=TEXT_COLOUR
        )
        filter_label.pack(side="left", padx=(0, 5))
    
        # get unique categories from spells
        categories = ["All"]
        for spell in self.game.all_spells:
            if spell.category and spell.category not in categories:
                categories.append(spell.category)
        categories.sort(key=lambda x: (x != "All", x))
    
        # filter dropdown
        self.filter_var = tk.StringVar(value="All")
    
        filter_dropdown = ttk.Combobox(
            search_frame,
            textvariable=self.filter_var,
            values=categories,
            state="readonly",
            width=12,
            font=("Georgia", 10)
        )
        filter_dropdown.pack(side="left")
        filter_dropdown.bind("<<ComboboxSelected>>", lambda e: self.apply_filters())

    def apply_filters(self):
        # filters spell list based on search and category
    
        search_term = self.search_var.get().lower().strip() if self.search_var else ""
        category_filter = self.filter_var.get() if self.filter_var else "All"
    
        self.filtered_spells = []
    
        for spell in self.game.all_spells:
            # check search term
            if search_term:
                name_match = spell.name and search_term in spell.name.lower()
                incantation_match = spell.incantation and search_term in spell.incantation.lower()
                effect_match = spell.effect and search_term in spell.effect.lower()
            
                if not (name_match or incantation_match or effect_match):
                    continue
                
            # check category filter
            if category_filter != "All":
                if spell.category != category_filter:
                    continue
                
            self.filtered_spells.append(spell)
        
        # refresh spell list
        self.refresh_spell_list()    
        
    def refresh_spell_list(self):
        # clears and repopulates spell list
    
        # destroy existing rows
        for row_frame in self.spell_labels:
            row_frame.destroy()
        self.spell_labels = []
        self.spell_image_labels = []
    
        # repopulate with filtered spells
        for spell in self.filtered_spells:
            img_label = self.create_spell_row(self.scrollable_frame, spell)
            self.spell_image_labels.append((img_label, spell))
    
        # show message if no results
        if not self.filtered_spells:
            no_results = tk.Label(
                self.scrollable_frame,
                text="No spells found",
                font=("Georgia", 12, "italic"),
                bg=PAGE_COLOUR,
                fg=LABEL_COLOUR
            )
            no_results.pack(pady=20)
            self.spell_labels.append(no_results)
    
        # reload images for new filtered list
        self.root.after(100, lambda: self.load_spell_images_async(0))
    
    # source: tkinter canvas with scrollbar for scrollable content
    # https://docs.python.org/3/library/tkinter.html#the-canvas-widget
    # source: ttk style for custom scrollbar styling
    # https://docs.python.org/3/library/tkinter.ttk.html#tkinter.ttk.Style
    def create_spell_list(self):
        # creates scrollable spell list on left page
        
        list_frame = tk.Frame(self.canvas, bg=PAGE_COLOUR)
        
        # canvas for scrolling
        self.list_canvas = tk.Canvas(
            list_frame,
            width=320,
            height=450,
            bg=PAGE_COLOUR,
            highlightthickness=0
        )
        
        # custom styled scrollbar
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "SpellBook.Vertical.TScrollbar",
            background=SCROLLBAR_BG,
            troughcolor=SCROLLBAR_TROUGH,
            arrowcolor=TEXT_COLOUR,
            bordercolor=PAGE_COLOUR,
            lightcolor=SCROLLBAR_BG,
            darkcolor=SCROLLBAR_BG
        )
        style.map(
            "SpellBook.Vertical.TScrollbar",
            background=[("pressed", TITLE_COLOUR), ("active", HOVER_COLOUR)]
        )
        
        scrollbar = ttk.Scrollbar(
            list_frame,
            orient="vertical",
            command=self.list_canvas.yview,
            style="SpellBook.Vertical.TScrollbar"
        )
        
        self.scrollable_frame = tk.Frame(self.list_canvas, bg=PAGE_COLOUR)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.list_canvas.configure(scrollregion=self.list_canvas.bbox("all"))
        )
        
        self.list_canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.list_canvas.configure(yscrollcommand=scrollbar.set)
        
        # mousewheel scrolling
        self.list_canvas.bind("<Enter>", self._bind_mousewheel)
        self.list_canvas.bind("<Leave>", self._unbind_mousewheel)
        
        # add spells
        self.spell_image_labels = []
        self.spell_labels = []
        
        for spell in self.game.all_spells:
            img_label = self.create_spell_row(self.scrollable_frame, spell)
            self.spell_image_labels.append((img_label, spell))
        
        self.list_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # place on canvas at correct position
        self.canvas.create_window(184, 130, anchor="nw", window=list_frame, tags="spell_list")
        
        # async load images
        self.root.after(100, lambda: self.load_spell_images_async(0))
    
    # source: tkinter mousewheel event binding for scroll functionality
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/event-types.html
    def _bind_mousewheel(self, event):
        self.list_canvas.bind_all("<MouseWheel>", self._on_mousewheel)
    
    def _unbind_mousewheel(self, event):
        self.list_canvas.unbind_all("<MouseWheel>")
    
    def _on_mousewheel(self, event):
        self.list_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
    
    def create_spell_row(self, parent, spell):
        # creates a single spell row
        
        row_frame = tk.Frame(parent, bg=PAGE_COLOUR, pady=5)
        row_frame.pack(fill="x", padx=5)
        
        # placeholder image
        img_label = tk.Label(
            row_frame, 
            bg=HOVER_COLOUR,
            width=8,
            height=4,
            relief="ridge"
        )
        img_label.pack(side="left", padx=(0, 10))
        
        # spell name
        name_label = tk.Label(
            row_frame,
            text=spell.name,
            font=("Georgia", 12),
            fg=TEXT_COLOUR,
            bg=PAGE_COLOUR,
            cursor="hand2",
            anchor="w"
        )
        name_label.pack(side="left", fill="x", expand=True)
        
        # click handlers
        row_frame.bind("<Button-1>", lambda e, s=spell: self.show_spell_details(s))
        img_label.bind("<Button-1>", lambda e, s=spell: self.show_spell_details(s))
        name_label.bind("<Button-1>", lambda e, s=spell: self.show_spell_details(s))
        
        # hover effects
        def on_enter(e):
            name_label.config(fg=TITLE_COLOUR)
            row_frame.config(bg=HOVER_COLOUR)
            name_label.config(bg=HOVER_COLOUR)
        
        def on_leave(e):
            name_label.config(fg=TEXT_COLOUR)
            row_frame.config(bg=PAGE_COLOUR)
            name_label.config(bg=PAGE_COLOUR)
        
        row_frame.bind("<Enter>", on_enter)
        row_frame.bind("<Leave>", on_leave)
        
        # track row frame for filtering
        self.spell_labels.append(row_frame)
        
        return img_label
    
    # source: tkinter after method for async image loading without blocking ui
    # https://docs.python.org/3/library/tkinter.html#tkinter.Tk.after
    def load_spell_images_async(self, index):
        # loads images one at a time
        
        if index >= len(self.spell_image_labels):
            print("All spell images loaded.")
            return
        
        if self.game.current_screen != "spell_book":
            return
        
        img_label, spell = self.spell_image_labels[index]
        
        if spell.image:
            try:
                photo = self.images.load_from_url(spell.image, size=(60, 60))
                if photo:
                    img_label.config(image=photo, width=60, height=60)
                    img_label.image = photo
            except Exception as e:
                print(f"Failed to load image for {spell.name}: {e}")
        
        self.root.after(100, lambda: self.load_spell_images_async(index + 1))
    
    def show_spell_details(self, spell):
        # displays spell info on right page
        
        self.sound.play_sfx("page_turn")
        self.selected_spell = spell
        
        # remove placeholder if shown
        if self.placeholder_shown:
            self.canvas.delete("details_placeholder")
            self.placeholder_shown = False
        
        # clear previous
        self.canvas.delete("spell_details")
        
        # positioning - matching right page area
        x_start = 600
        y_start = 145
        max_width = 320
        
        # title - with word wrap
        self.canvas.create_text(
            x_start, y_start,
            text=spell.name,
            font=("Georgia", 20, "bold"),
            fill=TITLE_COLOUR,
            anchor="nw",
            tags="spell_details",
            width=max_width
        )
        
        y_pos = y_start + 50
        
        # incantation
        if spell.incantation:
            self.canvas.create_text(
                x_start, y_pos,
                text="Incantation",
                font=("Georgia", 12, "bold"),
                fill=LABEL_COLOUR,
                anchor="nw",
                tags="spell_details"
            )
            y_pos += 22
            
            self.canvas.create_text(
                x_start, y_pos,
                text=f'"{spell.incantation}"',
                font=("Georgia", 12, "italic"),
                fill=VALUE_COLOUR,
                anchor="nw",
                tags="spell_details",
                width=max_width
            )
            y_pos += 40
        
        # category
        self.canvas.create_text(
            x_start, y_pos,
            text="Category",
            font=("Georgia", 12, "bold"),
            fill=LABEL_COLOUR,
            anchor="nw",
            tags="spell_details"
        )
        y_pos += 22
        self.canvas.create_text(
            x_start, y_pos,
            text=spell.category or "Unknown",
            font=("Georgia", 12),
            fill=VALUE_COLOUR,
            anchor="nw",
            tags="spell_details",
            width=max_width
        )
        y_pos += 35
        
        # effect
        self.canvas.create_text(
            x_start, y_pos,
            text="Effect",
            font=("Georgia", 12, "bold"),
            fill=LABEL_COLOUR,
            anchor="nw",
            tags="spell_details"
        )
        y_pos += 22
        
        effect_text = spell.effect or "No description available"
        
        self.canvas.create_text(
            x_start, y_pos,
            text=effect_text,
            font=("Georgia", 11),
            fill=VALUE_COLOUR,
            anchor="nw",
            tags="spell_details",
            width=max_width
        )
        
        # calculate how much space effect text takes
        lines_needed = max(1, len(effect_text) // 45 + 1)
        y_pos += 25 * lines_needed + 20
        
        # battle stats header
        self.canvas.create_text(
            x_start, y_pos,
            text="— Battle Stats —",
            font=("Georgia", 14, "bold"),
            fill=TITLE_COLOUR,
            anchor="nw",
            tags="spell_details"
        )
        y_pos += 35
        
        # damage
        self.canvas.create_text(
            x_start, y_pos,
            text="Damage",
            font=("Georgia", 12, "bold"),
            fill=LABEL_COLOUR,
            anchor="nw",
            tags="spell_details"
        )
        self.canvas.create_text(
            x_start + 100, y_pos,
            text=f"{spell.damage_min} - {spell.damage_max}",
            font=("Georgia", 12),
            fill=VALUE_COLOUR,
            anchor="nw",
            tags="spell_details"
        )
        y_pos += 28
        
        # accuracy
        self.canvas.create_text(
            x_start, y_pos,
            text="Accuracy",
            font=("Georgia", 12, "bold"),
            fill=LABEL_COLOUR,
            anchor="nw",
            tags="spell_details"
        )
        self.canvas.create_text(
            x_start + 100, y_pos,
            text=f"{spell.hit_chance}%",
            font=("Georgia", 12),
            fill=VALUE_COLOUR,
            anchor="nw",
            tags="spell_details"
        )
        
        # make sure back button stays on top
        self.canvas.tag_raise("back_button")