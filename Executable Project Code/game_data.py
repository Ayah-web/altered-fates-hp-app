# this python file has the game content and configs for the hp duels

# affects villain stats
# ranges from easy, medium, and hard
DIFFICULTY = {
    "easy": {
        "health_multiplier": 0.7,
        "damage_multiplier": 0.7,
        "accuracy_modifier": -5,
        "player_potions": 3,
        "player_spells": 5,
    },
    "medium": {
        "health_multiplier": 0.8,
        "damage_multiplier": 0.8,
        "accuracy_modifier": 0,
        "player_potions": 3,
        "player_spells": 4,
    },
    "hard": {
        "health_multiplier": 0.9,
        "damage_multiplier": 0.9,
        "accuracy_modifier": 3,
        "player_potions": 2,
        "player_spells": 3,
    },
}

# spells for the game 
GAME_SPELLS = [
    # attack (charms)
    "Stunning Spell",
    "Disarming Charm",
    "Knockback Jinx",
    "Severing Charm",
    "Fire-Making Spell",
    "Bombarda Maxima",
    
    # attack (curses)
    "Reductor Curse",
    "Blasting Curse",
    "Laceration Curse",
    "Full Body-Bind Curse",
    "Leg-Locker Curse",
    "Impediment Jinx",
    
    # defense
    "Shield Charm",
    "Salvio hexia",
    
    # special (required for dementor battle in prisoner of azkaban movie)
    "Patronus Charm",
]

# potions for the game
GAME_POTIONS = [
    "Wiggenweld Potion",
    "Healing Potion",
    "Antidote to Common Poisons",
    "Felix Felicis",
    "Strengthening Solution",
    "Invigoration Draught",
]

# custom made enemy for "prisoner of azkaban" movie
# (not from API, but was in the movie and is the only "duel" scene)
DEMENTOR = {
    'id': 'custom_dementor',
    'name': 'Dementor',
    'display_name': 'Dementor',
    'image': None,
    'description': 'A dark creature that feeds on human happiness',
}

# recommended loadouts for player per movie
MOVIE_RECOMMENDATIONS = {
    "Harry Potter and the Philosopher's Stone": {
        "spells": ["Stunning Spell", "Disarming Charm", "Knockback Jinx", "Shield Charm"],
        "potions": ["Wiggenweld Potion", "Healing Potion"],
    },
    "Harry Potter and the Chamber of Secrets": {
        "spells": ["Stunning Spell", "Disarming Charm", "Fire-Making Spell", "Shield Charm"],
        "potions": ["Wiggenweld Potion", "Antidote to Common Poisons"],
    },
    "Harry Potter and the Prisoner of Azkaban": {
        "spells": ["Patronus Charm", "Stunning Spell", "Shield Charm", "Impediment Jinx"],
        "potions": ["Wiggenweld Potion", "Strengthening Solution"],
        "note": "Patronus Charm is essential for this battle!",
    },
    "Harry Potter and the Goblet of Fire": {
        "spells": ["Disarming Charm", "Stunning Spell", "Shield Charm", "Impediment Jinx"],
        "potions": ["Healing Potion", "Felix Felicis"],
    },
    "Harry Potter and the Order of the Phoenix": {
        "spells": ["Stunning Spell", "Disarming Charm", "Reductor Curse", "Shield Charm"],
        "potions": ["Healing Potion", "Wiggenweld Potion"],
    },
    "Harry Potter and the Half-Blood Prince": {
        "spells": ["Laceration Curse", "Disarming Charm", "Stunning Spell", "Shield Charm"],
        "potions": ["Healing Potion", "Felix Felicis"],
    },
    "Harry Potter and the Deathly Hallows - Part 1": {
        "spells": ["Stunning Spell", "Disarming Charm", "Blasting Curse", "Shield Charm"],
        "potions": ["Healing Potion", "Strengthening Solution"],
    },
    "Harry Potter and the Deathly Hallows – Part 2": {
        "spells": ["Disarming Charm", "Stunning Spell", "Blasting Curse", "Laceration Curse"],
        "potions": ["Healing Potion", "Felix Felicis"],
        "note": "The final battle. Give it everything you've got!",
    },
}

# movie battle config
# difficulty according to relative villain power
MOVIE_BATTLES = {
    "Harry Potter and the Philosopher's Stone": {
        "villain": "Quirrell",
        "battle_type": "standard",
        "difficulty": 2,
        "stakes": "Protect the Philosopher's Stone",
        "description": "Stop Quirrell from stealing the Stone for Voldemort!",
        "win_message": "Excellent job! The Stone is safe. Voldemort is banished... for now?",
        "lose_message": "Oh no! Voldemort claims the Philosopher's Stone...",
        "canon_outcome": "win",
    },
    "Harry Potter and the Chamber of Secrets": {
        "villain": "Tom Riddle",
        "battle_type": "standard",
        "difficulty": 3,
        "stakes": "Save Ginny Weasley",
        "description": "Destroy that diary and defeat the memory of Tom Riddle!",
        "win_message": "The diary is destroyed. Ginny is saved!",
        "lose_message": "What have you done..Tom Riddle wins and grows stronger...",
        "canon_outcome": "win",
    },
    "Harry Potter and the Prisoner of Azkaban": {
        "villain": "Dementor",
        "battle_type": "patronus_required",
        "difficulty": 4,
        "stakes": "Master the Patronus Charm",
        "description": "The Dementors are closing in!",
        "win_message": "Your Patronus drives the Dementors away!",
        "lose_message": "The Dementors overwhelm you...So long dear friend..",
        "canon_outcome": "win",
        "hint": "Shh...Only a Patronus can repel a Dementor ;)",
    },
    "Harry Potter and the Goblet of Fire": {
        "villain": "Voldemort",
        "battle_type": "standard",
        "difficulty": 6,
        "stakes": "Escape the Graveyard",
        "description": "Voldemort has returned! Survive and escape to warn the others!",
        "win_message": "You escape! Quickly spread the news.",
        "lose_message": "The Dark Lord's power is absolute...You will never compare",
        "canon_outcome": "win",
    },
    "Harry Potter and the Order of the Phoenix": {
        "villain": "Bellatrix",
        "battle_type": "save_someone",
        "difficulty": 5,
        "stakes": "Save Sirius Black",
        "save_target": "Sirius Black",
        "description": "Bellatrix is dueling Sirius! Stop her before it's too late!",
        "win_message": "TIMELINE ALTERED: Sirius Black survives!",
        "lose_message": "Sirius fades to black... just as it was written.",
        "canon_outcome": "lose",
        "canon_quote": "The ones that love us never really leave us.",
    },
    "Harry Potter and the Half-Blood Prince": {
        "villain": "Snape",
        "battle_type": "save_someone",
        "difficulty": 7,
        "stakes": "Save Albus Dumbledore",
        "save_target": "Albus Dumbledore",
        "description": "Snape raises his wand at Dumbledore. Can you stop him?",
        "win_message": "TIMELINE ALTERED: Dumbledore lives! But at what cost?",
        "lose_message": "'Severus... please.' The promise is kept.",
        "canon_outcome": "lose",
        "canon_quote": "After all this time? Always.",
    },
    "Harry Potter and the Deathly Hallows - Part 1": {
        "villain": "Bellatrix",
        "battle_type": "save_someone",
        "difficulty": 5,
        "stakes": "Save Dobby",
        "save_target": "Dobby",
        "description": "Escape the Malfoy Manor! Protect Dobby from Bellatrix!",
        "win_message": "TIMELINE ALTERED: Dobby escapes unharmed!",
        "lose_message": "'Dobby is happy to be with his friend... Harry Potter.'",
        "canon_outcome": "lose",
        "canon_quote": "Here lies Dobby, a free elf at last.",
    },
    "Harry Potter and the Deathly Hallows – Part 2": {
        "villain": "Voldemort",
        "battle_type": "final_boss",
        "difficulty": 10,
        "stakes": "End this series of misfortune. Once and for all.",
        "description": "The final battle. Defeat Voldemort and end the war forever!",
        "win_message": "The Dark Lord falls. It's finally over.",
        "lose_message": "THE BOY WHO DIED: Darkness wins...",
        "canon_outcome": "win",
    },
}