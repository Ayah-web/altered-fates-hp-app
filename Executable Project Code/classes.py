# this python file has the classes of spell, potion, villain, player, and battle
# for the duels

# imports
import random
from game_data import DIFFICULTY

# SPELL CLASS
class Spell:
    # represents a spell the player or villain can cast
    
    def __init__(self, spell_data):
        self.id = spell_data.get('id')
        self.name = spell_data.get('name', 'Unknown Spell')
        self.incantation = spell_data.get('incantation')
        self.category = spell_data.get('category')
        self.effect = spell_data.get('effect')
        self.light = spell_data.get('light')
        self.image = spell_data.get('image')
        
        # game stats
        self.damage_min = 10
        self.damage_max = 30
        self.hit_chance = 70
        
        self._set_stats_by_category()
    
    def _set_stats_by_category(self):
        # adjusts spell stats based on category
        
        category = self.category.lower() if self.category else ""
        
        if "curse" in category or "dark" in category:
            self.damage_min = 20
            self.damage_max = 40
            self.hit_chance = 60
        
        elif "charm" in category:
            self.damage_min = 10
            self.damage_max = 25
            self.hit_chance = 80
        
        elif "jinx" in category or "hex" in category:
            self.damage_min = 15
            self.damage_max = 30
            self.hit_chance = 70
    
    # source: python documentation - random.randint
    # https://docs.python.org/3/library/random.html#random.randint
    def cast(self):
        # attempts to cast spell
        
        roll = random.randint(1, 100)
        hit = roll <= self.hit_chance
        
        if hit:
            possible_damage = list(range(self.damage_min, self.damage_max + 1, 5))
            damage = random.choice(possible_damage) if possible_damage else 0
            return True, damage
        
        return False, 0


# POTION CLASS
class Potion:
    # represents a potion the player can use
    
    def __init__(self, potion_data):
        self.id = potion_data.get('id')
        self.name = potion_data.get('name', 'Unknown Potion')
        self.effect = potion_data.get('effect')
        self.difficulty = potion_data.get('difficulty')
        self.ingredients = potion_data.get('ingredients')
        self.image = potion_data.get('image')
        
        # game stats
        self.heal_amount = 30
        self.is_used = False
        
        self._set_stats_by_difficulty()
    
    def _set_stats_by_difficulty(self):
        # harder potions the better the effects given
        
        difficulty = self.difficulty.lower() if self.difficulty else ""
        
        if "advanced" in difficulty:
            self.heal_amount = 50
        elif "moderate" in difficulty:
            self.heal_amount = 35
        elif "beginner" in difficulty:
            self.heal_amount = 20
    
    def use(self):
        # uses the potion
        
        if self.is_used:
            return 0
        
        self.is_used = True
        return self.heal_amount


# VILLAIN CLASS
class Villain:
    # represents an enemy the player will be against
    
    def __init__(self, villain_data, difficulty=1, game_difficulty="medium"):
        self.id = villain_data.get('id')
        self.name = villain_data.get('name', 'Unknown Villain')
        self.display_name = villain_data.get('display_name', self.name)
        self.image = villain_data.get('image')
        self.house = villain_data.get('house')
        
        # get difficulty settings
        settings = DIFFICULTY[game_difficulty]
        
        # base stats (scaled) by movie difficulty
        base_health = 80 + (difficulty * 20)
        base_damage_min = 10 + (difficulty * 2)
        base_damage_max = 25 + (difficulty * 5)
        base_accuracy = 60 + (difficulty * 2)
        
        # apply game difficulty multipliers
        self.max_health = int(base_health * settings["health_multiplier"])
        self.health = self.max_health
        self.damage_min = int(base_damage_min * settings["damage_multiplier"])
        self.damage_max = int(base_damage_max * settings["damage_multiplier"])
        self.hit_chance = base_accuracy + settings["accuracy_modifier"]
        
        # villain spell names for display
        self.spell_names = [
            "Stunning Spell",
            "Disarming Charm",
            "Full Body-Bind Curse",
            "Cruciatus Curse",
        ]
    
    # source: python documentation - random.choice
    # https://docs.python.org/3/library/random.html#random.choice
    def choose_attack(self):
        # villain attacks
        
        spell_name = random.choice(self.spell_names)
        
        roll = random.randint(1, 100)
        hit = roll <= self.hit_chance
        
        if hit:
            possible_damage = list(range(self.damage_min, self.damage_max + 1, 5))
            damage = random.choice(possible_damage)
            return spell_name, True, damage
        
        return spell_name, False, 0
    
    def take_damage(self, damage):
        # reduces villain health
        self.health = max(0, self.health - damage)
    
    def is_alive(self):
        # checks if villain is alive
        return self.health > 0
    
    def get_stats(self):
        # returns stats dict for preview screen
        return {
            "health": self.max_health,
            "damage_min": self.damage_min,
            "damage_max": self.damage_max,
            "accuracy": self.hit_chance,
        }


# PLAYER CLASS
class Player:
    # represents the player character
    
    def __init__(self, name="Harry Potter"):
        self.name = name
        self.max_health = 100
        self.health = self.max_health
        self.spells = []
        self.potions = []
    
    def add_spell(self, spell):
        # adds a spell to player slots
        if isinstance(spell, Spell):
            self.spells.append(spell)
    
    def add_potion(self, potion):
        # adds a potion to player slots
        if isinstance(potion, Potion):
            self.potions.append(potion)
    
    def cast_spell(self, spell_index):
        # casts spell by index
        
        if 0 <= spell_index < len(self.spells):
            spell = self.spells[spell_index]
            hit, damage = spell.cast()
            return spell.name, hit, damage
        
        return None, False, 0
    
    def use_potion(self, potion_index):
        # uses potion by index
        
        if 0 <= potion_index < len(self.potions):
            potion = self.potions[potion_index]
            
            if not potion.is_used:
                heal = potion.use()
                self.heal(heal)
                return potion.name, heal
        
        return None, 0
    
    def take_damage(self, damage):
        # reduces player health
        self.health = max(0, self.health - damage)
    
    def heal(self, amount):
        # restores player health
        self.health = min(self.max_health, self.health + amount)
    
    def is_alive(self):
        # checks if player is alive
        return self.health > 0
    
    def get_available_potions(self):
        # returns unused potions
        return [p for p in self.potions if not p.is_used]
    
    def reset(self):
        # resets player for new battle
        self.health = self.max_health
        for potion in self.potions:
            potion.is_used = False


# BATTLE CLASS
class Battle:
    # manages a battle between player and villain
    
    def __init__(self, player, villain, movie_data):
        self.player = player
        self.villain = villain
        self.movie_data = movie_data
        
        # battle state
        self.is_active = True
        self.turn = "player"
        self.turn_count = 0
        self.battle_log = []
        
        # outcome
        self.winner = None
        self.canon_outcome = movie_data.get('canon_outcome', 'win')
    
    def player_attack(self, spell_index):
        # player attacks villain
        
        if self.turn != "player" or not self.is_active:
            return None
        
        spell_name, hit, damage = self.player.cast_spell(spell_index)
        
        if hit:
            self.villain.take_damage(damage)
            message = f"{spell_name} hits for {damage} damage!"
        else:
            message = f"{spell_name} missed!"
        
        self.battle_log.append(message)
        self._check_battle_end()
        
        if self.is_active:
            self.turn = "villain"
        
        return {
            'spell': spell_name,
            'hit': hit,
            'damage': damage,
            'message': message
        }
    
    def player_use_potion(self, potion_index):
        # player uses a potion
        
        if self.turn != "player" or not self.is_active:
            return None
        
        potion_name, heal = self.player.use_potion(potion_index)
        
        if potion_name:
            message = f"Used {potion_name}! Restored {heal} HP."
            self.battle_log.append(message)
            self.turn = "villain"
            
            return {
                'potion': potion_name,
                'heal': heal,
                'message': message
            }
        
        return None
    
    def villain_attack(self):
        # villain attacks player
        
        if self.turn != "villain" or not self.is_active:
            return None
        
        spell_name, hit, damage = self.villain.choose_attack()
        
        if hit:
            self.player.take_damage(damage)
            message = f"{self.villain.display_name} casts {spell_name} for {damage} damage!"
        else:
            message = f"{self.villain.display_name}'s {spell_name} missed!"
        
        self.battle_log.append(message)
        self._check_battle_end()
        
        if self.is_active:
            self.turn = "player"
            self.turn_count += 1
        
        return {
            'spell': spell_name,
            'hit': hit,
            'damage': damage,
            'message': message
        }
    
    def _check_battle_end(self):
        # checks if battle should end
        
        if not self.villain.is_alive():
            self.is_active = False
            self.winner = "player"
        
        elif not self.player.is_alive():
            self.is_active = False
            self.winner = "villain"
    
    def get_outcome_message(self):
        # returns win/lose message
        
        if self.winner == "player":
            return self.movie_data.get('win_message', 'You won!')
        
        return self.movie_data.get('lose_message', 'You lost...')
    
    def is_canon(self):
        # checks if outcome matches actual movie
        
        if self.canon_outcome == "win":
            return self.winner == "player"
        
        return self.winner == "villain"
    
    def get_canon_quote(self):
        # returns canon quote if available
        return self.movie_data.get('canon_quote', None)