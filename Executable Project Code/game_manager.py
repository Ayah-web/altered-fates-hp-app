# this python file manages game state and screen navigation

# imports
from api_handler import get_spell_by_name, get_potion_by_name, get_all_villains
from classes import Spell, Potion, Villain, Player, Battle
from game_data import GAME_SPELLS, GAME_POTIONS, MOVIE_BATTLES, DEMENTOR, DIFFICULTY


class GameManager:
    # coordinates game state and data
    
    def __init__(self):
        # game state
        self.current_screen = "main_menu"
        self.selected_movie = None
        self.selected_difficulty = "medium"
        self.is_muted = False
        self.netflix_intro_played = False
        
        # player and battle
        self.player = None
        self.current_villain = None
        self.current_battle = None
        
        # loaded data from API
        self.all_spells = []
        self.all_potions = []
        self.all_villains = {}
        
        # player selections for battle
        self.selected_spells = []
        self.selected_potions = []
    
    def load_game_data(self):
        # loads all spells, potions, and villains from API
        
        print("Loading spells...")
        for spell_name in GAME_SPELLS:
            spell_data = get_spell_by_name(spell_name)
            if spell_data:
                self.all_spells.append(Spell(spell_data))
                print(f" {spell_name} found")
            else:
                print(f" {spell_name} not found!")
        
        print("\nLoading potions...")
        for potion_name in GAME_POTIONS:
            potion_data = get_potion_by_name(potion_name)
            if potion_data:
                self.all_potions.append(Potion(potion_data))
                print(f" {potion_name} found")
            else:
                print(f" {potion_name} not found!")
        
        print("\nLoading villains...")
        self.all_villains = get_all_villains()
        for name in self.all_villains:
            print(f" {name} found")
        
        print("\nGame data loaded!")
        return True
    
    def get_spell_by_name(self, name):
        # finds a loaded spell by name
        for spell in self.all_spells:
            if spell.name == name:
                return spell
        return None
    
    def get_potion_by_name(self, name):
        # finds a loaded potion by name
        for potion in self.all_potions:
            if potion.name == name:
                return potion
        return None
    
    def select_movie(self, movie_title):
        # sets the selected movie for battle
        if movie_title in MOVIE_BATTLES:
            self.selected_movie = movie_title
            return True
        return False
    
    def set_difficulty(self, difficulty):
        # sets game difficulty
        if difficulty in DIFFICULTY:
            self.selected_difficulty = difficulty
            return True
        return False
    
    def get_villain_preview_stats(self):
        # returns villain stats for preview screen
        if not self.selected_movie:
            return None
        
        movie_data = MOVIE_BATTLES[self.selected_movie]
        villain_name = movie_data["villain"]
        base_difficulty = movie_data["difficulty"]
        
        settings = DIFFICULTY[self.selected_difficulty]
        
        base_health = 80 + (base_difficulty * 20)
        base_damage_min = 10 + (base_difficulty * 2)
        base_damage_max = 25 + (base_difficulty * 5)
        base_accuracy = 60 + (base_difficulty * 2)
        
        return {
            "name": villain_name,
            "health": int(base_health * settings["health_multiplier"]),
            "damage_min": int(base_damage_min * settings["damage_multiplier"]),
            "damage_max": int(base_damage_max * settings["damage_multiplier"]),
            "accuracy": base_accuracy + settings["accuracy_modifier"],
            "player_spells": settings["player_spells"],
            "player_potions": settings["player_potions"],
        }
    
    def add_spell_to_loadout(self, spell):
        # adds spell to player's battle loadout
        max_spells = DIFFICULTY[self.selected_difficulty]["player_spells"]
        
        if len(self.selected_spells) < max_spells:
            if spell not in self.selected_spells:
                self.selected_spells.append(spell)
                return True
        return False
    
    def remove_spell_from_loadout(self, spell):
        # removes spell from loadout
        if spell in self.selected_spells:
            self.selected_spells.remove(spell)
            return True
        return False
    
    def add_potion_to_loadout(self, potion):
        # adds potion to player's battle loadout
        max_potions = DIFFICULTY[self.selected_difficulty]["player_potions"]
        
        if len(self.selected_potions) < max_potions:
            if potion not in self.selected_potions:
                self.selected_potions.append(potion)
                return True
        return False
    
    def remove_potion_from_loadout(self, potion):
        # removes potion from loadout
        if potion in self.selected_potions:
            self.selected_potions.remove(potion)
            return True
        return False
    
    def clear_loadout(self):
        # clears selected spells and potions
        self.selected_spells = []
        self.selected_potions = []
    
    def is_loadout_ready(self):
        # checks if player has selected enough spells and potions
        settings = DIFFICULTY[self.selected_difficulty]
        spells_ready = len(self.selected_spells) == settings["player_spells"]
        potions_ready = len(self.selected_potions) == settings["player_potions"]
        return spells_ready and potions_ready
    
    def start_battle(self):
        # initializes battle with current selections
        if not self.selected_movie or not self.is_loadout_ready():
            return False
        
        movie_data = MOVIE_BATTLES[self.selected_movie]
        villain_name = movie_data["villain"]
        
        # create player
        self.player = Player("Harry Potter")
        
        # add selected spells and potions to player
        for spell in self.selected_spells:
            spell_data = get_spell_by_name(spell.name)
            if spell_data:
                self.player.add_spell(Spell(spell_data))
        
        for potion in self.selected_potions:
            potion_data = get_potion_by_name(potion.name)
            if potion_data:
                self.player.add_potion(Potion(potion_data))
        
        # create villain
        if villain_name == "Dementor":
            villain_data = DEMENTOR.copy()
        else:
            villain_data = self.all_villains.get(villain_name)
        
        if not villain_data:
            return False
        
        self.current_villain = Villain(
            villain_data,
            difficulty=movie_data["difficulty"],
            game_difficulty=self.selected_difficulty
        )
        
        # create battle
        self.current_battle = Battle(self.player, self.current_villain, movie_data)
        
        return True
    
    def player_cast_spell(self, spell_index):
        # player attacks with selected spell
        if not self.current_battle or not self.current_battle.is_active:
            return None
        
        return self.current_battle.player_attack(spell_index)
    
    def player_use_potion(self, potion_index):
        # player uses selected potion
        if not self.current_battle or not self.current_battle.is_active:
            return None
        
        return self.current_battle.player_use_potion(potion_index)
    
    def villain_turn(self):
        # villain attacks
        if not self.current_battle or not self.current_battle.is_active:
            return None
        
        return self.current_battle.villain_attack()
    
    def is_battle_over(self):
        # checks if battle has ended
        if not self.current_battle:
            return True
        return not self.current_battle.is_active
    
    def get_battle_result(self):
        # returns battle outcome info
        if not self.current_battle:
            return None
        
        return {
            "winner": self.current_battle.winner,
            "is_canon": self.current_battle.is_canon(),
            "message": self.current_battle.get_outcome_message(),
            "quote": self.current_battle.get_canon_quote(),
        }
    
    def reset_for_new_battle(self):
        # resets state for a new battle
        self.selected_movie = None
        self.current_villain = None
        self.current_battle = None
        self.clear_loadout()
        
        if self.player:
            self.player.reset()
    
    def toggle_mute(self):
        # toggles sound on/off
        self.is_muted = not self.is_muted
        return self.is_muted
    
    def get_movie_list(self):
        # returns list of all movie titles
        return list(MOVIE_BATTLES.keys())
    
    def get_movie_data(self, movie_title):
        # returns movie battle data
        return MOVIE_BATTLES.get(movie_title)