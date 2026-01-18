# this python file handles the game's audios

# imports
import pygame
import os


class SoundManager:
    # manages game sounds and music
    
    def __init__(self, assets_path="assets/sounds"):
        # source: pygame mixer documentation
        # https://www.pygame.org/docs/ref/mixer.html
        pygame.mixer.init()
        
        self.assets_path = assets_path
        self.is_muted = False
        self.current_music = None
        
        # sound file paths
        self.music = {
            "menu": "menu_music.mp3",
            "battle": "battle_music.mp3",
        }
        
        self.sfx = {
            "spell_cast": "spell_cast.mp3",
            "page_turn": "page_turn.mp3",
            "button_click": "click.mp3",
            "potion": "potion.mp3",          
            "victory": "victory.mp3",        
            "defeat": "defeat.mp3",          
            "netflix": "netflix_sound.mp3"
        }
        
        # load sound effects into memory
        self.loaded_sfx = {}
        self._load_sfx()
    
    def _load_sfx(self):
        # preloads sound effects
        for name, filename in self.sfx.items():
            filepath = os.path.join(self.assets_path, filename)
            if os.path.exists(filepath):
                self.loaded_sfx[name] = pygame.mixer.Sound(filepath)
                print(f"Loaded: {filename}")
            else:
                print(f"Not found: {filepath}")
    
    def play_music(self, music_name):
        # plays background music on loop
        
        # stop any playing sound effects first                       
        self.stop_all_sfx()
        
        # only restart if different music
        if self.current_music == music_name and pygame.mixer.music.get_busy():
            return
        
        if music_name not in self.music:
            return
        
        filepath = os.path.join(self.assets_path, self.music[music_name])
        
        if os.path.exists(filepath):
            try:                                                     
                pygame.mixer.music.load(filepath)
            
                # only play if not muted                             
                if not self.is_muted:                                
                    pygame.mixer.music.play(-1)
            
                # set current music AFTER successfully loading       
                self.current_music = music_name
            except Exception as e:                                   
                print(f"Error playing music: {e}")
    
    def stop_music(self):
        # stops current music
        pygame.mixer.music.stop()
        self.current_music = None
        
    def stop_all_sfx(self):
    # stops all currently playing sound effects
        for sound in self.loaded_sfx.values():
            sound.stop()
    
    def play_sfx(self, sfx_name):
        # plays sound effect once
        if self.is_muted:
            return
        
        if sfx_name in self.loaded_sfx:
            self.loaded_sfx[sfx_name].play()
    
    def toggle_mute(self):
        # toggles sound on/off
        self.is_muted = not self.is_muted
        
        if self.is_muted:
            pygame.mixer.music.pause()
            self.stop_all_sfx() 
        else:
            # resume music if it was playing                         
            if self.current_music:                                  
                try:
                    # try to unpause first
                    pygame.mixer.music.unpause()
                
                    # if music isn't playing after unpause, restart it  
                    if not pygame.mixer.music.get_busy():               
                        filepath = os.path.join(self.assets_path, self.music[self.current_music])  
                        if os.path.exists(filepath):                  
                            pygame.mixer.music.load(filepath)          
                            pygame.mixer.music.play(-1)               
                except Exception as e:                              
                    print(f"Error resuming music: {e}")     
        
        return self.is_muted
    
    def set_music_volume(self, volume):
        # sets music volume 
        pygame.mixer.music.set_volume(volume)
    
    def set_sfx_volume(self, volume):
        # sets sfx volume
        for sound in self.loaded_sfx.values():
            sound.set_volume(volume)