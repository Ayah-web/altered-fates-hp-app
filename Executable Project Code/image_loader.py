# this python file handles loading images for tkinter

# source: pillow documentation
# https://pillow.readthedocs.io/en/stable/
from PIL import Image, ImageTk
import os
import requests
from io import BytesIO


class ImageLoader:
    # loads and caches images
    
    def __init__(self, assets_path="assets"):
        self.assets_path = assets_path
        self.cache = {}
    
    def load_image(self, filename, size=None):
        # loads image from file
        
        cache_key = f"{filename}_{size}"
        
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        filepath = os.path.join(self.assets_path, filename)
        
        if not os.path.exists(filepath):
            print(f"Image not found: {filepath}")
            return None
        
        try:
            image = Image.open(filepath)
            
            if size:
                image = image.resize(size, Image.Resampling.LANCZOS)
            
            photo = ImageTk.PhotoImage(image)
            self.cache[cache_key] = photo
            
            return photo
        
        except Exception as e:
            print(f"Error loading {filepath}: {e}")
            return None
    
    def load_background(self, filename):
        # loads background (1100x650)
        return self.load_image(f"backgrounds/{filename}", size=(1100, 650))
    
    def load_icon(self, filename):
        # loads icon (40x40)
        return self.load_image(f"icons/{filename}", size=(40, 40))
    
    def load_character(self, filename):
        # loads character (250x350)
        return self.load_image(f"characters/{filename}", size=(250, 350))
    
    def load_from_url(self, url, size=(250, 350)):
        # loads image from URL (for villain images from API)
        
        if not url:
            return None
        
        cache_key = f"url_{url}_{size}"
        
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        try:
            response = requests.get(url, timeout=10)
            image = Image.open(BytesIO(response.content))
            image = image.resize(size, Image.Resampling.LANCZOS)
            
            photo = ImageTk.PhotoImage(image)
            self.cache[cache_key] = photo
            
            return photo
        
        except Exception as e:
            print(f"Error loading from URL: {e}")
            return None
    
    def clear_cache(self):
        # clears cache
        self.cache.clear()