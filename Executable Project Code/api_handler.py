# this python file handles all api calls to Potter DB for harry potter duels game

# imports
import requests
import random

# source: potter db api documentation
# https://docs.potterdb.com/
BASE_URL = "https://api.potterdb.com/v1"

# source: requests library documentation - passing parameters in urls
# https://docs.python-requests.org/en/latest/user/quickstart/#passing-parameters-in-urls
# source: real python - python requests library guide
# https://realpython.com/python-requests/#query-string-parameters
def fetch_all(endpoint, filters=None, sort=None):
    # fetches all items from endpoint with limitation
    # endpoint: api endpoint (spells, potions, movies, characters)
    
    items = []
    page = 1
    
    while True:
        params = {
            'page[number]': page,
            'page[size]': 100
        }
        
        # source: potter db api documentation - ransack filtering
        # https://docs.potterdb.com/
        # dict of filter params
        if filters:
            for key, value in filters.items():
                params[f'filter[{key}]'] = value
        
        # sort field
        if sort:
            params['sort'] = sort
        
        try:
            response = requests.get(
                f"{BASE_URL}/{endpoint}",
                params=params,
                timeout=10
            )
            
            # source: requests library documentation - response status codes
            # https://docs.python-requests.org/en/latest/user/quickstart/#response-status-codes
            if response.status_code != 200:
                break
            
            # source: requests library documentation - json response content
            # https://docs.python-requests.org/en/latest/user/quickstart/#json-response-content
            data = response.json().get('data', [])
            
            if not data:
                break
            
            items.extend(data)
            page += 1
        
        except requests.RequestException:
            break
    
    return items


def fetch_one(endpoint, id_or_slug):
    # fetches single item by id or slug
    
    try:
        response = requests.get(
            f"{BASE_URL}/{endpoint}/{id_or_slug}",
            timeout=10
        )
        
        if response.status_code == 200:
            return response.json().get('data', {})
            
    except requests.RequestException:
        pass
    
    return None


# SPELL FUNCTIONS


def get_spells(category=None, name_search=None, sort=None):
    # fetches spells with optional filters, filtering by category, and search by name
    
    filters = {}
    
    if category:
        filters['category_cont'] = category
    
    if name_search:
        filters['name_cont'] = name_search
    
    raw_spells = fetch_all('spells', filters if filters else None, sort)

    return [extract_spell(s) for s in raw_spells]


def get_spell_by_name(name):
    # fetches specific spell by name
    
    results = get_spells(name_search=name)
    
    for spell in results:
        if spell['name'] and spell['name'].lower() == name.lower():
            return spell
    
    return results[0] if results else None


def get_spell_categories():
    # gets all unique spell categories
    
    spells = get_spells()
    categories = set()
    
    for spell in spells:
        if spell.get('category'):
            categories.add(spell['category'])
    
    return sorted(list(categories))


# source: potter db api documentation - spell attributes
# https://docs.potterdb.com/
def extract_spell(spell):
    # extracts spell data from raw api response
    
    attrs = spell.get('attributes', {})
    
    return {
        'id': spell.get('id'),
        'slug': attrs.get('slug'),
        'name': attrs.get('name'),
        'incantation': attrs.get('incantation'),
        'category': attrs.get('category'),
        'effect': attrs.get('effect'),
        'light': attrs.get('light'),
        'hand': attrs.get('hand'),
        'creator': attrs.get('creator'),
        'image': attrs.get('image'),
        'wiki': attrs.get('wiki')
    }


# POTION FUNCTIONS


def get_potions(difficulty=None, name_search=None, sort=None):
    # fetches potions with optional filters, can search by difficulty and name
    
    filters = {}
    
    if difficulty:
        filters['difficulty_cont'] = difficulty
    
    if name_search:
        filters['name_cont'] = name_search
    
    # sort field
    raw_potions = fetch_all('potions', filters if filters else None, sort)
    
    return [extract_potion(p) for p in raw_potions]


def get_potion_by_name(name):
    # fetches specific potion by name
    
    results = get_potions(name_search=name)
    
    for potion in results:
        if potion['name'] and potion['name'].lower() == name.lower():
            return potion
    
    return results[0] if results else None


def get_potions_difficulty():
    # gets all unique potion difficulties
    
    potions = get_potions()
    difficulty = set()
    
    for potion in potions:
        if potion.get('difficulty'):
            difficulty.add(potion['difficulty'])
    
    return sorted(list(difficulty))


# source: potter db api documentation - potion attributes
# https://docs.potterdb.com/
def extract_potion(potion):
    # extracts potion data from raw api response
    
    attrs = potion.get('attributes', {})
    
    return {
        'id': potion.get('id'),
        'slug': attrs.get('slug'),
        'name': attrs.get('name'),
        'effect': attrs.get('effect'),
        'difficulty': attrs.get('difficulty'),
        'ingredients': attrs.get('ingredients'),
        'characteristics': attrs.get('characteristics'),
        'side_effects': attrs.get('side_effects'),
        'time': attrs.get('time'),
        'inventors': attrs.get('inventors'),
        'manufacturers': attrs.get('manufacturers'),
        'image': attrs.get('image'),
        'wiki': attrs.get('wiki')
    }


# MOVIE FUNCTIONS


def get_movies():
    # fetches only harry potter movies 
    # (not fantastic beasts, i want to stick to original HP movies)
    
    filters = {'title_cont': 'Harry'}
    raw_movies = fetch_all('movies', filters)
    
    movies = [extract_movie(m) for m in raw_movies]
    movies.sort(key=lambda x: x['release_date'] or '')
    
    return movies


def get_movie_by_title(title):
    # fetches specific movie by title
    
    filters = {'title_cont': title}
    raw_movies = fetch_all('movies', filters)
    
    if raw_movies:
        return extract_movie(raw_movies[0])
    
    return None


# source: potter db api documentation - movie attributes
# https://docs.potterdb.com/
def extract_movie(movie):
    # extracts movie data from raw api response
    
    attrs = movie.get('attributes', {})
    
    return {
        'id': movie.get('id'),
        'slug': attrs.get('slug'),
        'title': attrs.get('title'),
        'release_date': attrs.get('release_date'),
        'running_time': attrs.get('running_time'),
        'rating': attrs.get('rating'),
        'budget': attrs.get('budget'),
        'box_office': attrs.get('box_office'),
        'summary': attrs.get('summary'),
        'poster': attrs.get('poster'),
        'trailer': attrs.get('trailer'),
        'directors': attrs.get('directors', []),
        'wiki': attrs.get('wiki')
    }


# CHARACTER FUNCTIONS


def get_characters(name_search=None, house=None, sort=None):
    # fetches characters with optional filters, can search by name and hogwarts house
    
    filters = {}
    
    if name_search:
        filters['name_cont'] = name_search
    
    if house:
        filters['house_cont'] = house
    
    raw_characters = fetch_all('characters', filters if filters else None, sort)
    
    return [extract_character(c) for c in raw_characters]


def get_character_by_name(name):
    # fetches specific character by name
    
    results = get_characters(name_search=name)
    
    # try exact match first
    for character in results:
        if character['name'] and character['name'].lower() == name.lower():
            return character
    
    # try partial match
    for character in results:
        if character['name'] and name.lower() in character['name'].lower():
            return character
    
    return results[0] if results else None


# source: potter db api documentation - character attributes
# https://docs.potterdb.com/
def extract_character(character):
    # extracts character data from raw api response
    
    attrs = character.get('attributes', {})
    
    return {
        'id': character.get('id'),
        'slug': attrs.get('slug'),
        'name': attrs.get('name'),
        'alias_names': attrs.get('alias_names', []),
        'image': attrs.get('image'),
        'species': attrs.get('species'),
        'gender': attrs.get('gender'),
        'house': attrs.get('house'),
        'born': attrs.get('born'),
        'died': attrs.get('died'),
        'blood_status': attrs.get('blood_status'),
        'eye_color': attrs.get('eye_color'),
        'hair_color': attrs.get('hair_color'),
        'wand': attrs.get('wand', []),
        'patronus': attrs.get('patronus'),
        'boggart': attrs.get('boggart'),
        'jobs': attrs.get('jobs', []),
        'titles': attrs.get('titles', []),
        'family_members': attrs.get('family_members', []),
        'nationality': attrs.get('nationality'),
        'animagus': attrs.get('animagus'),
        'wiki': attrs.get('wiki')
    }


# VILLAIN FUNCTIONS


def get_villain(name):
    # fetches villain character data for battle
    
    return get_character_by_name(name)


def get_all_villains():
    # fetches all main villains for the game
    
    villain_names = [
        ("Quirinus Quirrell", "Quirrell"),
        ("Tom Marvolo Riddle", "Tom Riddle"),
        ("Bellatrix Lestrange", "Bellatrix"),
        ("Severus Snape", "Snape"),
    ]
    
    villains = {}
    
    for api_name, display_name in villain_names:
        villain = get_character_by_name(api_name)
        if villain:
            villain['display_name'] = display_name
            villains[display_name] = villain
    
    if "Tom Riddle" in villains:
        voldemort = villains["Tom Riddle"].copy()
        voldemort['display_name'] = "Voldemort"
        villains["Voldemort"] = voldemort
    
    return villains


# BATTLE UTILITY FUNCTIONS


# source: python documentation - random.choice
# https://docs.python.org/3/library/random.html#random.choice
def get_random_spell(spell_list):
    # picks random spell for villain to use
    
    if not spell_list:
        return None
    return random.choice(spell_list)


# source: python documentation - random.choice
# https://docs.python.org/3/library/random.html#random.choice
def get_random_damage(min_damage, max_damage):
    # damage in multiples of 5 
    # (so health bar is easier to draw for me)
    possible_values = list(range(min_damage, max_damage + 1, 5))
    return random.choice(possible_values)


# source: python documentation - random.randint
# https://docs.python.org/3/library/random.html#random.randint
def check_spell_hits(hit_chance=70):
    # 70% chance to hit by default, can change per spell type later
    roll = random.randint(1, 100)
    return roll <= hit_chance
    