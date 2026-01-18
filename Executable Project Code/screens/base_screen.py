# this python file has the base class for all game screens

# imports
import tkinter as tk
from PIL import Image, ImageTk
import os


class BaseScreen:
    # shared functionality for all screens
    
    def __init__(self, app):
        # reference to main app
        self.app = app
        self.root = app.root
        self.canvas = app.canvas
        self.game = app.game
        self.sound = app.sound
        self.images = app.images
        
        # gif tracking
        self.gif_frames = []
        self.gif_frame_index = 0
        self.gif_after_id = None
        
        # mute button reference
        self.mute_button = None
        self.mute_fg = "#ffffff"
    
    def show(self):
        # override in subclass
        pass
    
    def hide(self):
        # cleanup when leaving screen
        self.stop_gif()
    
    # gif handling
    
    # source: pillow documentation - gif handling
    # https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html#gif
    def load_gif(self, filepath):
        # loads all frames from a gif
        
        self.gif_frames = []
        
        try:
            gif = Image.open(filepath)
            
            while True:
                frame = gif.copy().convert("RGBA")
                frame = frame.resize(
                    (self.app.WINDOW_WIDTH, self.app.WINDOW_HEIGHT), 
                    Image.Resampling.LANCZOS
                )
                photo = ImageTk.PhotoImage(frame)
                
                duration = gif.info.get('duration', 100)
                self.gif_frames.append((photo, duration))
                
                gif.seek(gif.tell() + 1)
        
        except EOFError:
            pass
        
        return len(self.gif_frames) > 0
    
    def play_gif(self, loop=True, on_complete=None):
        # animates gif frames on canvas
        
        if not self.gif_frames:
            if on_complete:
                on_complete()
            return
        
        frame, duration = self.gif_frames[self.gif_frame_index]
        
        self.canvas.delete("gif")
        self.canvas.create_image(0, 0, anchor="nw", image=frame, tags="gif")
        self.canvas.tag_lower("gif")
        
        self.gif_frame_index += 1
        
        if self.gif_frame_index >= len(self.gif_frames):
            if loop:
                self.gif_frame_index = 0
            else:
                if on_complete:
                    self.root.after(100, on_complete)
                return
        
        self.gif_after_id = self.root.after(
            duration, 
            lambda: self.play_gif(loop, on_complete)
        )
    
    def stop_gif(self):
        # stops gif animation
        
        if self.gif_after_id:
            self.root.after_cancel(self.gif_after_id)
            self.gif_after_id = None
        
        self.gif_frame_index = 0
    
    # ui helper
    
    def clear_canvas(self):
        # removes all canvas items and widgets
        
        self.stop_gif()
        self.canvas.delete("all")
        
        for widget in self.canvas.winfo_children():
            widget.destroy()
    
    # source: tkinter canvas documentation
    # https://anzeljg.github.io/rin2/book2/2405/docs/tkinter/create_rectangle.html
    def create_invisible_button(self, x, y, width, height, command):
        # creates clickable area over baked-in button
        
        btn = self.canvas.create_rectangle(
            x, y, x + width, y + height,
            fill="",
            outline="",
            tags="button"
        )
        
        self.canvas.tag_bind(btn, "<Button-1>", lambda e: command())
        self.canvas.tag_bind(btn, "<Enter>", lambda e: self.canvas.config(cursor="hand2"))
        self.canvas.tag_bind(btn, "<Leave>", lambda e: self.canvas.config(cursor=""))
        
        return btn
    
    def load_background_image(self, filepath):
        # loads and displays a static background image
        
        try:
            bg_image = Image.open(filepath)
            bg_image = bg_image.resize(
                (self.app.WINDOW_WIDTH, self.app.WINDOW_HEIGHT), 
                Image.Resampling.LANCZOS
            )
            # store reference to prevent garbage collection
            self.bg_photo = ImageTk.PhotoImage(bg_image)
            self.canvas.create_image(0, 0, anchor="nw", image=self.bg_photo, tags="bg")
            return True
        except Exception as e:
            print(f"Error loading background: {e}")
            return False
        
    def create_mute_button(self, position="right",custom_pos=None):
        # creates a mute/unmute toggle button
        
        if custom_pos:
            x, y = custom_pos
        elif position == "right":
            # mirror of back arrow on right side
            x, y = 1000, 30
        elif position == "left":
            x, y = 30, 580
        else:
            x, y = 1000, 30
        
        # get current mute state
        is_muted = self.sound.is_muted
        
        # mute button text
        mute_text = "[ MUTED ]" if is_muted else "[ SOUND ]"
        
        self.mute_button = tk.Label(
            self.canvas,
            text=mute_text,
            font=("Courier New", 11, "bold"),
            bg= "#000000",
            fg= "#ffffff",
            cursor="hand2",
            padx=8,
            pady=4
        )
        
        # hover effect
        def on_enter(e):
            self.mute_button.config(fg="#00ff00")
        
        def on_leave(e):
            self.mute_button.config(fg=self.mute_fg)
        
        self.mute_button.bind("<Enter>", on_enter)
        self.mute_button.bind("<Leave>", on_leave)
        self.mute_button.bind("<Button-1>", lambda e: self.toggle_mute())
        
        self.canvas.create_window(x, y, window=self.mute_button, anchor="nw", tags="mute_button")
    
    def toggle_mute(self):
        # toggles sound on/off
        is_muted = self.sound.toggle_mute()
        
        if self.mute_button:
            if is_muted:
                self.mute_button.config(text="[ MUTED ]")
            else:
                self.mute_button.config(text="[ SOUND ]")