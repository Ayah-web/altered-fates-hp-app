# this python file has the main battle screen for dueling villains

# imports

# source: python tkinter documentation
# https://docs.python.org/3/library/tkinter.html
# source: tkinter messagebox for dialog popups
# https://docs.python.org/3/library/tkinter.messagebox.html
# source: python random module
# https://docs.python.org/3/library/random.html
import tkinter as tk
from tkinter import messagebox
import os
import random
from screens.base_screen import BaseScreen
from game_data import DIFFICULTY


# colour palette 
BG_COLOUR = "#000000"
TEXT_COLOUR = "#ffffff"
TEXT_RED = "#ff4444"
TEXT_GREEN = "#00ff00"
TEXT_YELLOW = "#ffff00"
TEXT_DIM = "#888888"
LOADOUT_NORMAL = "#1a1a1a"
LOADOUT_HOVER = "#8B0000"
LOADOUT_ACTIVE = "#4a4a4a"
BORDER_COLOUR = "#000000"

# layout measurements
BACK_BTN_AREA = (30, 30, 100, 110)

BATTLE_LOG_POS = (153.7, 11.9)
BATTLE_LOG_SIZE = (636.8, 132.2)

PLAYER_LOADOUT_POS = (828.8, 90.1)
PLAYER_LOADOUT_SIZE = (247.5, 522)

PLAYER_COMMANDS_POS = (153.7, 508)
PLAYER_COMMANDS_SIZE = (636.8, 120)

VILLAIN_IMAGE_POS = (470, 320)
VILLAIN_IMAGE_SIZE = (150, 180)


# spell-specific reactions when villains get hit
SPELL_REACTIONS = {
    "Stunning Spell": {
        "default": [
            "*staggers backward*",
            "*shakes off the daze*",
            "You think that can stop me?!",
        ],
        "Quirrell": [
            "*stumbles* M-master, I feel weak...",
            "*blinks rapidly* What... where...",
        ],
        "Voldemort": [
            "*barely flinches* Pathetic.",
            "I am beyond such simple magic!",
        ],
        "Dementor": [
            "*wavers momentarily*",
            "*drifts back slightly*",
        ],
    },
    "Disarming Charm": {
        "default": [
            "*grips wand tighter*",
            "You'll have to do better than that!",
            "*nearly loses wand*",
        ],
        "Snape": [
            "The same trick your father used...",
            "*catches wand mid-air* Predictable.",
        ],
        "Bellatrix": [
            "*cackles* My wand loves me too much!",
            "Nice try, little Potter!",
        ],
        "Tom Riddle": [
            "Expelliarmus? Really?",
            "*wand trembles but holds*",
        ],
    },
    "Knockback Jinx": {
        "default": [
            "*flies backward*",
            "*crashes into wall*",
            "*struggles to regain footing*",
        ],
        "Voldemort": [
            "*slides back slightly* Impressive force...",
            "*absorbs the impact* Is that all?",
        ],
        "Bellatrix": [
            "*tumbles* Ooh, feisty!",
            "*rolls and springs back up*",
        ],
    },
    "Severing Charm": {
        "default": [
            "*robes tear*",
            "Aaargh! You'll pay for that!",
            "*clutches wound*",
        ],
        "Snape": [
            "*bleeds* Sectumsempra was better...",
            "A cutting curse? How crude.",
        ],
        "Quirrell": [
            "*turban loosens* N-no, not the turban!",
            "*whimpers in pain*",
        ],
    },
    "Fire-Making Spell": {
        "default": [
            "*robes catch fire* AARGH!",
            "*pats out flames frantically*",
            "FIRE?! You dare?!",
        ],
        "Quirrell": [
            "*screams* IT BURNS! MASTER!",
            "*flesh sizzles* No! Just like your mother's love!",
        ],
        "Voldemort": [
            "*flames dance around him* Fire cannot harm me!",
            "*extinguishes with a wave*",
        ],
        "Dementor": [
            "*recoils from the light*",
            "*robes smolder and hiss*",
        ],
    },
    "Bombarda Maxima": {
        "default": [
            "*explosion throws them back*",
            "*debris rains down*",
            "*coughs through dust* You'll regret that!",
        ],
        "Bellatrix": [
            "*laughs maniacally through explosion*",
            "BOOM! I love explosions!",
        ],
        "Voldemort": [
            "*shield absorbs most of blast*",
            "*emerges from smoke* Destruction... I approve.",
        ],
    },
    "Reductor Curse": {
        "default": [
            "*blasted backward*",
            "*shield shatters*",
            "Reducto? Trying to blast me apart?!",
        ],
        "Snape": [
            "*blocks partially* Crude but effective...",
            "*staggers* You learned something after all.",
        ],
        "Tom Riddle": [
            "*form flickers* You cannot destroy a memory so easily!",
            "*pieces reform* I am eternal!",
        ],
    },
    "Blasting Curse": {
        "default": [
            "*BOOM* Aaaaargh!",
            "*thrown violently*",
            "*struggles to rise*",
        ],
        "Quirrell": [
            "*body cracks* M-master... I'm failing...",
            "*screams in agony*",
        ],
        "Voldemort": [
            "*takes full blast* ...That actually hurt.",
            "*rage builds* NOW you've made me angry!",
        ],
    },
    "Laceration Curse": {
        "default": [
            "*deep cuts appear* AAARGH!",
            "*blood seeps through robes*",
            "*clutches wounds* You'll suffer for this!",
        ],
        "Snape": [
            "*smiles grimly* Sectumsempra... my own creation...",
            "Using my spell against me? Poetic.",
        ],
        "Bellatrix": [
            "*licks blood* Ooh, you DO have some darkness!",
            "*scars form* Battle souvenirs!",
        ],
    },
    "Full Body-Bind Curse": {
        "default": [
            "*muscles lock up briefly*",
            "*fights against paralysis*",
            "*breaks free with effort*",
        ],
        "Quirrell": [
            "*freezes completely* ...! ...!",
            "*body rigid* M-m-master... help...",
        ],
        "Voldemort": [
            "*resists completely* I cannot be bound!",
            "*laughs* Your magic is weak!",
        ],
    },
    "Leg-Locker Curse": {
        "default": [
            "*legs snap together*",
            "*hops awkwardly* RELEASE ME!",
            "*struggles against curse*",
        ],
        "Bellatrix": [
            "*falls over cackling* How childish!",
            "*bounces while cursing*",
        ],
        "Snape": [
            "*glares with contempt* A schoolyard jinx? Really?",
            "*breaks free immediately*",
        ],
    },
    "Impediment Jinx": {
        "default": [
            "*movements slow dramatically*",
            "*struggles against slowed time*",
            "*pushes through the effect*",
        ],
        "Dementor": [
            "*glides slower... but still advances*",
            "*cold intensifies despite slowness*",
        ],
        "Voldemort": [
            "*time seems to bend around him*",
            "You cannot slow death itself!",
        ],
    },
    "Shield Charm": {
        "default": [
            "*spell rebounds partially*",
            "A shield? Coward!",
            "*hammers against the barrier*",
        ],
        "Snape": [
            "Protego? Smart... for once.",
            "*probes for weaknesses*",
        ],
    },
    "Patronus Charm": {
        "default": [
            "*recoils from the light*",
            "*shields eyes from brightness*",
            "That light... it burns!",
        ],
        "Dementor": [
            "*SCREECHES and flees backward*",
            "*cloak disintegrates at edges*",
            "*forced away by pure light*",
        ],
        "Voldemort": [
            "*the light reveals his true form*",
            "A Patronus? Your happy memories mean nothing!",
        ],
        "Bellatrix": [
            "*hisses* That disgusting light!",
            "Love and happiness... WEAK!",
        ],
    },
    "Salvio hexia": {
        "default": [
            "*spell is deflected*",
            "*protective magic interferes*",
            "*frustrated* Your wards won't save you!",
        ],
    },
}

# villain dialogue after attacking (generic)
VILLAIN_ATTACK_LINES = {
    "Quirrell": [
        "M-master gives me strength!",
        "You cannot stop the Dark Lord!",
        "Foolish boy...",
        "The Stone will be ours!",
    ],
    "Tom Riddle": [
        "I am Lord Voldemort!",
        "Your mudblood friends cannot save you!",
        "The Chamber has been opened...",
        "I grow stronger with every moment!",
    ],
    "Dementor": [
        "*cold silence*",
        "*soul-draining presence*",
        "*icy breath*",
        "*reaches with rotting hand*",
    ],
    "Voldemort": [
        "Avada Kedavra!",
        "You dare face me, Potter?",
        "I cannot be defeated!",
        "Your parents begged for mercy too...",
        "There is no good and evil... only power!",
    ],
    "Bellatrix": [
        "I killed Sirius Black!",
        "Crucio!",
        "Ickle baby Potter!",
        "The Dark Lord will reward me!",
        "Come out, come out, little Harry!",
    ],
    "Snape": [
        "You're just like your father...",
        "Pathetic.",
        "Sectumsempra!",
        "You understand nothing, Potter.",
        "Blocked again and again until you learn...",
    ],
}

# generic villain hurt lines (fallback)
VILLAIN_HURT_LINES = {
    "Quirrell": [
        "N-no! Master, help me!",
        "Aaargh!",
        "This burns!",
    ],
    "Tom Riddle": [
        "Impossible!",
        "You'll pay for that!",
        "A lucky shot...",
    ],
    "Dementor": [
        "*recoils*",
        "*shrieks*",
        "*fades slightly*",
    ],
    "Voldemort": [
        "You dare!",
        "Impressive... but futile.",
        "Pain is nothing to me!",
    ],
    "Bellatrix": [
        "You'll regret that!",
        "How dare you!",
        "Aaaah! You filthy half-blood!",
    ],
    "Snape": [
        "...",
        "Adequate.",
        "Is that all?",
    ],
}

# miss taunts
VILLAIN_MISS_TAUNTS = {
    "Quirrell": "M-master protects me!",
    "Tom Riddle": "Too slow, Potter!",
    "Dementor": "*glides aside effortlessly*",
    "Voldemort": "You cannot touch me!",
    "Bellatrix": "*cackles* Missed me!",
    "Snape": "Pitiful aim. Just like your father.",
}

# villain reactions to player healing
VILLAIN_HEAL_REACTIONS = {
    "Quirrell": "H-healing won't save you!",
    "Tom Riddle": "Prolonging the inevitable...",
    "Dementor": "*watches with empty hunger*",
    "Voldemort": "Cling to life while you can!",
    "Bellatrix": "Ooh, Potter wants to play longer!",
    "Snape": "A brief respite... nothing more.",
}

# villain defeat lines
VILLAIN_DEFEAT_LINES = {
    "Quirrell": "N-no... Master... I have failed you...",
    "Tom Riddle": "This isn't over, Potter... I'll return...",
    "Dementor": "*dissipates into the shadows*",
    "Voldemort": "Impossible... I am LORD VOLDEMORT!",
    "Bellatrix": "The Dark Lord will avenge me!",
    "Snape": "...Perhaps you are not so useless after all.",
}

# villain victory lines
VILLAIN_VICTORY_LINES = {
    "Quirrell": "M-master! We've won!",
    "Tom Riddle": "The Boy Who Lived... comes to die.",
    "Dementor": "*descends upon your soul*",
    "Voldemort": "HARRY POTTER IS DEAD!",
    "Bellatrix": "I killed Harry Potter! I killed Harry Potter!",
    "Snape": "Just like your father... all arrogance, no substance.",
}


class BattleScreen(BaseScreen):
    # main battle screen for dueling villains
    
    def __init__(self, app):
        super().__init__(app)
        
        # battle state
        self.is_player_turn = True
        self.battle_over = False
        
        # ui elements
        self.battle_log_text = None
        self.input_entry = None
        self.loadout_buttons = []
        self.villain_image_label = None
        self.player_hp_label = None
        self.villain_hp_label = None
        
        # villain image reference
        self.villain_photo = None
        
        # dynamic loadout counts       
        self.max_spells = 5            
        self.max_potions = 3 
    
    def show(self):
        # displays battle screen
        self.clear_canvas()
        
        # reset state
        self.loadout_buttons = []
        self.is_player_turn = True
        self.battle_over = False
        self.villain_photo = None 
        
        self.game.current_screen = "battle"
        
        # get max spells/potions from difficulty                     
        difficulty = self.game.selected_difficulty                  
        self.max_spells = DIFFICULTY[difficulty]["player_spells"]    
        self.max_potions = DIFFICULTY[difficulty]["player_potions"]
        
        # start battle in game manager
        if not self.game.start_battle():
            messagebox.showerror("Error", "Failed to start battle!")
            self.app.show_screen("main_menu")
            return
        
        # load background
        bg_path = os.path.join(self.app.ASSETS_PATH, "images", "battle_bg.png")
        self.load_background_image(bg_path)
        
        # play battle music
        self.sound.play_music("battle")
        
        # create ui elements
        self.create_back_button()
        self.create_mute_button(position= "left")
        self.create_battle_log()
        self.create_villain_display()
        self.create_player_loadout()
        self.create_player_commands()
        
        # initial battle log messages
        self.add_log_message("=" * 40, "dim")
        self.add_log_message("BATTLE START!", "green")
        self.add_log_message(f"{self.game.player.name} VS {self.game.current_villain.display_name}", "normal")
        self.add_log_message("=" * 40, "dim")
        self.add_log_message("")
        self.show_hp_status()
        self.add_log_message("")
        self.add_log_message("Your turn! Choose a spell or potion.", "yellow")
    
    def create_back_button(self):
        # creates invisible back button area
        back_btn = self.canvas.create_rectangle(
            BACK_BTN_AREA[0], BACK_BTN_AREA[1],
            BACK_BTN_AREA[2], BACK_BTN_AREA[3],
            fill="", outline="", tags="back_button"
        )
        
        # bind events
        self.canvas.tag_bind(back_btn, "<Button-1>", lambda e: self.show_pause_menu())
        self.canvas.tag_bind(back_btn, "<Enter>", lambda e: self.canvas.config(cursor="hand2"))
        self.canvas.tag_bind(back_btn, "<Leave>", lambda e: self.canvas.config(cursor=""))
    
    # source: tkinter text widget with tag configuration for coloured text
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/text.html
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/text-methods.html
    def create_battle_log(self):
        # creates scrollable battle log area
        
        # frame for battle log
        log_frame = tk.Frame(
            self.canvas,
            bg=BG_COLOUR,
            highlightthickness=0
        )
        
        # scrollable text widget
        self.battle_log_text = tk.Text(
            log_frame,
            width=int(BATTLE_LOG_SIZE[0] / 8) - 4,
            height=int(BATTLE_LOG_SIZE[1] / 16),
            font=("Courier New", 10),
            bg=BG_COLOUR,
            fg=TEXT_COLOUR,
            state="disabled",
            wrap="word",
            borderwidth=0,
            highlightthickness=0
        )
        
        # configure text tags for colours
        # source: tkinter text widget tag configure for custom text colours
        # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/text-methods.html#tag_configure
        self.battle_log_text.tag_configure("normal", foreground=TEXT_COLOUR)
        self.battle_log_text.tag_configure("red", foreground=TEXT_RED)
        self.battle_log_text.tag_configure("green", foreground=TEXT_GREEN)
        self.battle_log_text.tag_configure("yellow", foreground=TEXT_YELLOW)
        self.battle_log_text.tag_configure("dim", foreground=TEXT_DIM)
        
        # enable mouse wheel scrolling
        # source: tkinter mousewheel event binding
        # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/event-types.html
        self.battle_log_text.bind("<MouseWheel>", self._on_log_mousewheel)
        
        # scroll buttons frame (inside on right)
        scroll_frame = tk.Frame(log_frame, bg=BG_COLOUR)
        
        # scroll up button
        up_btn = tk.Label(
            scroll_frame,
            text="▲",
            font=("Courier New", 12, "bold"),
            bg=BG_COLOUR,
            fg=TEXT_DIM,
            cursor="hand2",
            padx=3,
            pady=2
        )
        up_btn.bind("<Enter>", lambda e: up_btn.config(fg=TEXT_GREEN))
        up_btn.bind("<Leave>", lambda e: up_btn.config(fg=TEXT_DIM))
        up_btn.bind("<Button-1>", lambda e: self.scroll_log_up())
        up_btn.pack(side="top", pady=(5, 0))
        
        # spacer to push arrows to top and bottom
        spacer = tk.Frame(scroll_frame, bg=BG_COLOUR)
        spacer.pack(side="top", fill="y", expand=True)
        
        # scroll down button
        down_btn = tk.Label(
            scroll_frame,
            text="▼",
            font=("Courier New", 12, "bold"),
            bg=BG_COLOUR,
            fg=TEXT_DIM,
            cursor="hand2",
            padx=3,
            pady=2
        )
        down_btn.bind("<Enter>", lambda e: down_btn.config(fg=TEXT_GREEN))
        down_btn.bind("<Leave>", lambda e: down_btn.config(fg=TEXT_DIM))
        down_btn.bind("<Button-1>", lambda e: self.scroll_log_down())
        down_btn.pack(side="bottom", pady=(0, 5))
        
        # pack widgets, text on left, scroll buttons on right
        self.battle_log_text.pack(side="left", fill="both", expand=True, padx=(5, 0), pady=5)
        scroll_frame.pack(side="right", fill="y")
        
        # place on canvas
        self.canvas.create_window(
            BATTLE_LOG_POS[0], BATTLE_LOG_POS[1],
            window=log_frame,
            anchor="nw",
            width=BATTLE_LOG_SIZE[0],
            height=BATTLE_LOG_SIZE[1],
            tags="battle_log"
        )
    
    # source: tkinter text widget yview scroll for programmatic scrolling
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/text-methods.html
    def scroll_log_up(self):
        # scrolls battle log up
        self.battle_log_text.yview_scroll(-3, "units")
    
    def scroll_log_down(self):
        # scrolls battle log down
        self.battle_log_text.yview_scroll(3, "units")
    
    # source: tkinter mousewheel event delta handling
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/event-handlers.html
    def _on_log_mousewheel(self, event):
        # handles mousewheel scroll for battle log
        self.battle_log_text.yview_scroll(int(-1 * (event.delta / 120)), "units")
    
    def add_log_message(self, message, tag="normal"):
        # adds a message to the battle log
        self.battle_log_text.config(state="normal")
        self.battle_log_text.insert("end", f"{message}\n", tag)
        self.battle_log_text.see("end")
        self.battle_log_text.config(state="disabled")
    
    def show_hp_status(self):
        # shows current HP for both player and villain
        player = self.game.player
        villain = self.game.current_villain
        
        self.add_log_message(f"{player.name} HP: {player.health}/{player.max_health}", "green")
        self.add_log_message(f"{villain.display_name} HP: {villain.health}/{villain.max_health}", "red")
    
    def create_villain_display(self):
        # creates villain image display in center
        
        villain = self.game.current_villain
        
        # frame for villain
        villain_frame = tk.Frame(self.canvas, bg=BG_COLOUR)
        
        # villain name
        name_label = tk.Label(
            villain_frame,
            text=villain.display_name.upper(),
            font=("Courier New", 12, "bold"),
            bg=BG_COLOUR,
            fg=TEXT_RED
        )
        name_label.pack(pady=(0, 5))
        
        # villain image container
        img_container = tk.Frame(
            villain_frame,
            bg="#1a1a1a",
            highlightbackground=TEXT_RED,
            highlightthickness=2
        )
        img_container.pack()
        
        # image label
        self.villain_image_label = tk.Label(
            img_container,
            bg="#1a1a1a",
            width=20,
            height=10
        )
        self.villain_image_label.pack(padx=2, pady=2)
        
        # try to load villain image
        self.load_villain_image(villain)
        
        # villain HP display
        self.villain_hp_label = tk.Label(
            villain_frame,
            text=f"HP: {villain.health}/{villain.max_health}",
            font=("Courier New", 11, "bold"),
            bg=BG_COLOUR,
            fg=TEXT_RED
        )
        self.villain_hp_label.pack(pady=(5, 0))
        
        # place on canvas
        self.canvas.create_window(
            VILLAIN_IMAGE_POS[0], VILLAIN_IMAGE_POS[1],
            window=villain_frame,
            anchor="center",
            tags="villain_display"
        )
    
    def load_villain_image(self, villain):
        # loads villain image from local file or api
        
        self.villain_photo = None  
        
        # check for local image first
        safe_name = villain.display_name.lower().replace(' ', '_')
        local_path = os.path.join(self.app.ASSETS_PATH, "images", f"{safe_name}.png")
        
        if os.path.exists(local_path):
            self.villain_photo = self.images.load_image(
                f"images/{safe_name}.png",
                size=VILLAIN_IMAGE_SIZE
            )
        else:
            # try api image
            image_url = villain.image
            if image_url:
                self.villain_photo = self.images.load_from_url(image_url, size=VILLAIN_IMAGE_SIZE)
        
        # apply image if loaded
        if self.villain_photo:
            self.villain_image_label.config(
                image=self.villain_photo,
                width=VILLAIN_IMAGE_SIZE[0],
                height=VILLAIN_IMAGE_SIZE[1]
            )
            self.villain_image_label.image = self.villain_photo
        else:                                                        
            # show placeholder text if no image                      
            self.villain_image_label.config(                         
            text="[NO IMAGE]",                                  
            font=("Courier New", 10),                            
            fg=TEXT_DIM,                                        
            width=VILLAIN_IMAGE_SIZE[0] // 8,                    
            height=VILLAIN_IMAGE_SIZE[1] // 16                   
        )   
    
    def create_player_loadout(self):
        # creates clickable loadout panel on right side
        
        # main frame - no border
        loadout_frame = tk.Frame(
            self.canvas,
            bg=BG_COLOUR,
            highlightthickness=0
        )
        
        # player HP display at top
        self.player_hp_label = tk.Label(
            loadout_frame,
            text=f"HP: {self.game.player.health}/{self.game.player.max_health}",
            font=("Courier New", 11, "bold"),
            bg=BG_COLOUR,
            fg=TEXT_GREEN
        )
        self.player_hp_label.pack(pady=(10, 15))
        
        # spells header
        spells_header = tk.Label(
            loadout_frame,
            text="SPELLS",
            font=("Courier New", 10),
            bg=BG_COLOUR,
            fg=TEXT_DIM
        )
        spells_header.pack(pady=(5, 5))
        
        # spell buttons
        for i, spell in enumerate(self.game.player.spells):
            btn = self.create_loadout_button(
                loadout_frame,
                f"[{i+1}] {spell.name}",
                lambda idx=i: self.cast_spell(idx),
                "spell",
                i
            )
            btn.pack(fill="x", padx=10, pady=2)
            self.loadout_buttons.append(btn)
        
        # potions header
        potions_header = tk.Label(
            loadout_frame,
            text="POTIONS",
            font=("Courier New", 10),
            bg=BG_COLOUR,
            fg=TEXT_DIM
        )
        potions_header.pack(pady=(20, 5))
        
        # potion buttons
        for i, potion in enumerate(self.game.player.potions):
            btn = self.create_loadout_button(
                loadout_frame,
                f"[P{i+1}] {potion.name}",
                lambda idx=i: self.use_potion(idx),
                "potion",
                i
            )
            btn.pack(fill="x", padx=10, pady=2)
            self.loadout_buttons.append(btn)
        
        # place on canvas
        self.canvas.create_window(
            PLAYER_LOADOUT_POS[0], PLAYER_LOADOUT_POS[1],
            window=loadout_frame,
            anchor="nw",
            width=PLAYER_LOADOUT_SIZE[0],
            height=PLAYER_LOADOUT_SIZE[1],
            tags="player_loadout"
        )
    
    def create_loadout_button(self, parent, text, command, btn_type, index):
        # creates a styled loadout button
        
        btn = tk.Label(
            parent,
            text=text,
            font=("Courier New", 10),
            bg=LOADOUT_NORMAL,
            fg=TEXT_COLOUR,
            pady=8,
            cursor="hand2"
        )
        
        # store button info
        btn.btn_type = btn_type
        btn.btn_index = index
        btn.is_active = False
        btn.is_used = False
        
        # hover effects
        def on_enter(e):
            if not btn.is_active and not btn.is_used and self.is_player_turn:
                btn.config(bg=LOADOUT_HOVER)
        
        def on_leave(e):
            if not btn.is_active and not btn.is_used:
                btn.config(bg=LOADOUT_NORMAL)
        
        def on_click(e):
            if self.is_player_turn and not self.battle_over and not btn.is_used:
                command()
        
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        btn.bind("<Button-1>", on_click)
        
        return btn
    
    # source: tkinter entry widget for text input
    # https://docs.python.org/3/library/tkinter.html#the-entry-widget
    # source: tkinter binding return key for form submission
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/event-types.html
    def create_player_commands(self):
        # creates player command input area
        
        # frame for commands - no border
        cmd_frame = tk.Frame(
            self.canvas,
            bg=BG_COLOUR,
            highlightthickness=0
        )
        
        # dynamic instruction text based on loadout size             
        spell_range = f"1-{self.max_spells}"                         
        potion_range = f"P1-P{self.max_potions}" 
    
        instructions = tk.Label(
            cmd_frame,
            text=f"Type command: {spell_range} for spells, {potion_range} for potions",
            font=("Courier New", 10),
            bg=BG_COLOUR,
            fg=TEXT_DIM
        )
        instructions.pack(pady=(10, 5))
        
        # input frame
        input_frame = tk.Frame(cmd_frame, bg=BG_COLOUR)
        input_frame.pack(pady=5)
        
        # prompt
        prompt = tk.Label(
            input_frame,
            text="> ",
            font=("Courier New", 12, "bold"),
            bg=BG_COLOUR,
            fg=TEXT_GREEN
        )
        prompt.pack(side="left")
        
        # input entry
        self.input_entry = tk.Entry(
            input_frame,
            font=("Courier New", 12),
            bg="#111111",
            fg=TEXT_COLOUR,
            insertbackground=TEXT_COLOUR,
            borderwidth=0,
            width=40
        )
        self.input_entry.pack(side="left", padx=(0, 10))
        
        # bind enter key
        self.input_entry.bind("<Return>", lambda e: self.process_command())
        
        # focus on entry
        self.input_entry.focus_set()
        
        # place on canvas
        self.canvas.create_window(
            PLAYER_COMMANDS_POS[0], PLAYER_COMMANDS_POS[1],
            window=cmd_frame,
            anchor="nw",
            width=PLAYER_COMMANDS_SIZE[0],
            height=PLAYER_COMMANDS_SIZE[1],
            tags="player_commands"
        )
    
    def process_command(self):
        # processes typed command from player
        
        if self.battle_over or not self.is_player_turn:
            return
        
        command = self.input_entry.get().strip().lower()
        self.input_entry.delete(0, "end")
        
        if not command:
            return
        
        # spell commands (dynamic based on max_spells)                              
        valid_spell_commands = [str(i) for i in range(1, self.max_spells + 1)]      
        if command in valid_spell_commands:                                          
            idx = int(command) - 1
            if idx < len(self.game.player.spells):
                self.cast_spell(idx)
            else:
                self.add_log_message(f"Invalid spell: {command}", "yellow")
            return                                                                   
    
        # potion commands (dynamic based on max_potions)                           
        valid_potion_commands = [f"p{i}" for i in range(1, self.max_potions + 1)]   
        if command in valid_potion_commands:                                         
            idx = int(command[1]) - 1
            if idx < len(self.game.player.potions):
                self.use_potion(idx)
            else:
                self.add_log_message(f"Invalid potion: {command}", "yellow")
            return                                                                   
    
        self.add_log_message(f"Unknown command: {command}", "yellow")
    
    # source: python random choice for selecting random elements from list
    # https://docs.python.org/3/library/random.html#random.choice
    def get_spell_reaction(self, spell_name, villain_name):
        # gets appropriate reaction for spell hitting villain
        
        if spell_name in SPELL_REACTIONS:
            spell_data = SPELL_REACTIONS[spell_name]
            
            # check for villain-specific reaction first
            if villain_name in spell_data:
                return random.choice(spell_data[villain_name])
            
            # fall back to default reaction for this spell
            if "default" in spell_data:
                return random.choice(spell_data["default"])
        
        # fall back to generic hurt lines
        if villain_name in VILLAIN_HURT_LINES:
            return random.choice(VILLAIN_HURT_LINES[villain_name])
        
        return "*takes damage*"
    
    # source: tkinter after method for delayed execution
    # https://docs.python.org/3/library/tkinter.html#tkinter.Tk.after
    def cast_spell(self, spell_index):
        # player casts a spell
        
        if self.battle_over or not self.is_player_turn:
            return
        
        # set button to active state
        self.set_button_active(spell_index, "spell")
        
        # play sound
        self.sound.play_sfx("spell_cast")
        
        # execute spell
        result = self.game.player_cast_spell(spell_index)
        
        if not result:
            return
        
        # log the action
        self.add_log_message("")
        self.add_log_message(f"You cast {result['spell']}!", "normal")
        
        if result['hit']:
            self.add_log_message(f"It hits for {result['damage']} damage!", "green")
            
            # get spell-specific or villain-specific reaction
            villain_name = self.game.current_villain.display_name
            reaction = self.get_spell_reaction(result['spell'], villain_name)
            self.add_log_message(f'{villain_name}: {reaction}', "dim")
        else:
            self.add_log_message("But it missed!", "yellow")
            
            # villain taunt on miss
            villain_name = self.game.current_villain.display_name
            if villain_name in VILLAIN_MISS_TAUNTS:
                self.add_log_message(f'{villain_name}: {VILLAIN_MISS_TAUNTS[villain_name]}', "dim")
        
        # update villain HP display
        self.update_villain_hp()
        
        # check if battle ended
        if self.game.is_battle_over():
            self.end_battle()
            return
        
        # switch to villain turn
        self.is_player_turn = False
        self.reset_button_states()
        
        # villain attacks after delay
        self.root.after(1500, self.villain_turn)
    
    def use_potion(self, potion_index):
        # player uses a potion
        
        if self.battle_over or not self.is_player_turn:
            return
        
        # check if already used
        if potion_index < len(self.game.player.potions):
            if self.game.player.potions[potion_index].is_used:
                self.add_log_message("That potion has already been used!", "yellow")
                return
        
        # set button to active state
        self.set_button_active(potion_index, "potion")
        
        # play potion sound                      # ← ADDED
        self.sound.play_sfx("potion")
        
        # execute potion use
        result = self.game.player_use_potion(potion_index)
        
        if not result:
            return
        
        # log the action
        self.add_log_message("")
        self.add_log_message(f"You drink {result['potion']}!", "normal")
        self.add_log_message(f"Restored {result['heal']} HP!", "green")
        
        # villain reaction to player healing
        villain_name = self.game.current_villain.display_name
        if villain_name in VILLAIN_HEAL_REACTIONS:
            self.add_log_message(f'{villain_name}: {VILLAIN_HEAL_REACTIONS[villain_name]}', "dim")
        
        # update player HP display
        self.update_player_hp()
        
        # mark potion button as used
        self.mark_potion_used(potion_index)
        
        # switch to villain turn
        self.is_player_turn = False
        self.reset_button_states()
        
        # villain attacks after delay
        self.root.after(1500, self.villain_turn)
    
    def set_button_active(self, index, btn_type):
        # sets a button to active (grey) state
        for btn in self.loadout_buttons:
            if btn.btn_type == btn_type and btn.btn_index == index:
                btn.config(bg=LOADOUT_ACTIVE)
                btn.is_active = True
    
    def reset_button_states(self):
        # resets all buttons to normal state
        for btn in self.loadout_buttons:
            btn.is_active = False
            if not btn.is_used:
                btn.config(bg=LOADOUT_NORMAL)
    
    def mark_potion_used(self, index):
        # marks a potion button as used (greyed out permanently)
        for btn in self.loadout_buttons:
            if btn.btn_type == "potion" and btn.btn_index == index:
                btn.is_used = True
                btn.config(bg=TEXT_DIM, fg="#666666")
                btn.config(text=btn.cget("text") + " (USED)")
                btn.config(cursor="")
    
    def villain_turn(self):
        # villain takes their turn
        
        if self.battle_over:
            return
        
        # log villain turn
        self.add_log_message("")
        self.add_log_message(f"{self.game.current_villain.display_name}'s turn...", "dim")
        
        # play sound
        self.sound.play_sfx("spell_cast")
        
        # villain attacks
        result = self.game.villain_turn()
        
        if not result:
            self.is_player_turn = True
            return
        
        # log the attack
        villain_name = self.game.current_villain.display_name
        
        if result['hit']:
            self.add_log_message(f"{villain_name} casts {result['spell']}!", "normal")
            self.add_log_message(f"You take {result['damage']} damage!", "red")
            
            # villain attack dialogue
            if villain_name in VILLAIN_ATTACK_LINES:
                line = random.choice(VILLAIN_ATTACK_LINES[villain_name])
                self.add_log_message(f'{villain_name}: "{line}"', "dim")
        else:
            self.add_log_message(f"{villain_name} casts {result['spell']}...", "normal")
            self.add_log_message("But it missed!", "yellow")
            self.add_log_message("You: *dodges*", "dim")
        
        # update player HP display
        self.update_player_hp()
        
        # check if battle ended
        if self.game.is_battle_over():
            self.end_battle()
            return
        
        # back to player turn
        self.is_player_turn = True
        self.add_log_message("")
        self.add_log_message("Your turn!", "yellow")
    
    def update_player_hp(self):
        # updates player HP label
        player = self.game.player
        self.player_hp_label.config(text=f"HP: {player.health}/{player.max_health}")
        
        # change colour based on health percentage
        if player.health < player.max_health * 0.3:
            self.player_hp_label.config(fg=TEXT_RED)
        elif player.health < player.max_health * 0.6:
            self.player_hp_label.config(fg=TEXT_YELLOW)
        else:
            self.player_hp_label.config(fg=TEXT_GREEN)
    
    def update_villain_hp(self):
        # updates villain HP label
        villain = self.game.current_villain
        self.villain_hp_label.config(text=f"HP: {villain.health}/{villain.max_health}")
    
    def end_battle(self):
        # ends the battle and shows result
        self.battle_over = True
        
        result = self.game.get_battle_result()
        
        self.add_log_message("")
        self.add_log_message("=" * 40, "dim")
        
        villain_name = self.game.current_villain.display_name
        
        if result['winner'] == "player":
            self.add_log_message("VICTORY!", "green")
            self.sound.play_sfx("victory") 
            
            # villain defeat line
            if villain_name in VILLAIN_DEFEAT_LINES:
                self.add_log_message(f'{villain_name}: "{VILLAIN_DEFEAT_LINES[villain_name]}"', "dim")
        else:
            self.add_log_message("DEFEAT...", "red")
            self.sound.play_sfx("defeat") 
            
            # villain victory line
            if villain_name in VILLAIN_VICTORY_LINES:
                self.add_log_message(f'{villain_name}: "{VILLAIN_VICTORY_LINES[villain_name]}"', "dim")
        
        self.add_log_message("=" * 40, "dim")
        
        # go to outcome screen after delay
        self.root.after(2500, lambda: self.app.show_screen("outcome"))
    
    # source: tkinter messagebox yesnocancel for pause menu dialog
    # https://docs.python.org/3/library/tkinter.messagebox.html#tkinter.messagebox.askyesnocancel
    def show_pause_menu(self):
        # shows pause menu when back button clicked
        self.sound.play_sfx("button_click")
        
        result = messagebox.askyesnocancel(
            "Pause",
            "Game Paused\n\nYes = Restart Battle\nNo = Quit to Main Menu\nCancel = Resume"
        )
        
        if result is True:
            # restart battle
            self.game.player.reset()
            self.show()
        elif result is False:
            # quit to main menu
            self.game.reset_for_new_battle()
            self.app.show_screen("main_menu")
        # if None (cancel), resume
    
    def hide(self):
        # cleanup when leaving screen
        super().hide()