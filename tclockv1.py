import tkinter as tk
from datetime import datetime
import winsound
import threading

class TransparentClock:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Transparent Clock")
        
        # Make window transparent and always on top
        self.root.attributes('-alpha', 0.7)  # 70% opacity
        self.root.attributes('-topmost', True)
        self.root.overrideredirect(True)  # Remove window borders
        
        # Set window background
        self.root.configure(bg='black')
        
        # Default settings
        self.default_font_size = 60
        self.default_font_index = 0
        
        # Font settings with 10 predefined sizes
        self.font_sizes = [40, 50, 60, 70, 80, 90, 100, 120, 140, 160]
        self.current_size_index = 2  # Start at 60 (index 2)
        self.font_size = self.font_sizes[self.current_size_index]
        
        # Use fonts with best digital appearance available
        self.fonts = ['Arial', 'Courier New', 'Times New Roman', 'DS-Digital', 'Consolas']
        self.current_font_index = self.default_font_index
        
        # Color schemes: [text_color, background_color]
        self.color_schemes = [
            ['#00FF00', 'black'],      # Green on black (default)
            ['#FF0000', 'black'],      # Red on black
            ['#0080FF', 'black'],      # Blue on black
            ['#FFFF00', 'black'],      # Yellow on black
            ['#FF00FF', 'black']       # Magenta on black
        ]
        self.current_color_index = 0
        
        # Chime settings
        self.last_hour = datetime.now().hour
        self.chime_enabled = True
        
        # Create time label with error handling
        try:
            self.time_label = tk.Label(
                self.root,
                font=(self.fonts[self.current_font_index], self.font_size, 'bold'),
                fg=self.color_schemes[self.current_color_index][0],
                bg=self.color_schemes[self.current_color_index][1]
            )
        except Exception as e:
            # Fallback font if there's an issue
            self.time_label = tk.Label(
                self.root,
                font=('Arial', self.font_size, 'bold'),
                fg=self.color_schemes[self.current_color_index][0],
                bg=self.color_schemes[self.current_color_index][1]
            )
        self.time_label.pack(padx=20, pady=20, expand=True)
        
        # Dragging state
        self.dragging = False
        self.drag_start_x = 0
        self.drag_start_y = 0
        
        # Maximized state
        self.is_maximized = False
        self.normal_geometry = None
        self.normal_font_size = self.font_size
        
        # Minimized state
        self.is_minimized = False
        self.minimized_geometry = None
        
        # Bind events
        self.time_label.bind('<ButtonPress-1>', self.on_left_press)
        self.time_label.bind('<ButtonRelease-1>', self.on_left_release)
        self.time_label.bind('<B1-Motion>', self.on_move)
        self.time_label.bind('<Button-3>', self.change_font)
        self.time_label.bind('<Double-Button-1>', self.toggle_maximize)
        self.time_label.bind('<Shift-Button-1>', self.change_color_scheme)
        self.time_label.bind('<Control-Button-1>', self.toggle_chime)
        self.root.bind('<Escape>', lambda e: self.root.quit())
        self.root.bind('<Alt-F4>', lambda e: self.root.quit())
        self.root.bind('<Control-Key-m>', self.toggle_minimize)  # Ctrl+M as Windows+M alternative
        self.root.bind('<Alt-Key-m>', self.toggle_minimize)      # Alt+M as another option
        
        # Position window in center of screen initially
        self.center_window()
        
        # Make window focusable for key bindings
        self.root.focus_set()
        
        # Start clock update
        self.update_time()
    
    def center_window(self):
        # Center the window on screen
        self.root.update_idletasks()
        window_width = self.root.winfo_reqwidth()
        window_height = self.root.winfo_reqheight()
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        
        self.root.geometry(f'+{x}+{y}')
        
    def update_time(self):
        now = datetime.now()
        current_time = now.strftime('%H:%M:%S')
        self.time_label.config(text=current_time)
        
        # Check for hour change and play chime
        current_hour = now.hour
        if current_hour != self.last_hour and self.chime_enabled:
            self.last_hour = current_hour
            self.play_chime()
        
        self.root.after(1000, self.update_time)
    
    def on_left_press(self, event):
        self.drag_start_x = event.x
        self.drag_start_y = event.y
        self.dragging = False
    
    def on_left_release(self, event):
        # If not dragged, increase font size
        if not self.dragging:
            self.increase_font_size()
    
    def on_move(self, event):
        self.dragging = True
        deltax = event.x - self.drag_start_x
        deltay = event.y - self.drag_start_y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f'+{x}+{y}')
    
    def increase_font_size(self):
        # Cycle through predefined font sizes
        self.current_size_index = (self.current_size_index + 1) % len(self.font_sizes)
        self.font_size = self.font_sizes[self.current_size_index]
        self.update_font()
    
    def change_font(self, event):
        self.current_font_index = (self.current_font_index + 1) % len(self.fonts)
        self.update_font()
    
    def update_font(self):
        try:
            self.time_label.config(
                font=(self.fonts[self.current_font_index], self.font_size, 'bold')
            )
        except Exception as e:
            # Fallback to Arial if font fails
            self.time_label.config(
                font=('Arial', self.font_size, 'bold')
            )
    
    def change_color_scheme(self, event):
        # Cycle through color schemes
        self.current_color_index = (self.current_color_index + 1) % len(self.color_schemes)
        self.update_colors()
    
    def update_colors(self):
        # Update label colors
        self.time_label.config(
            fg=self.color_schemes[self.current_color_index][0],
            bg=self.color_schemes[self.current_color_index][1]
        )
        # Update root background to match
        self.root.configure(bg=self.color_schemes[self.current_color_index][1])
    
    def play_chime(self):
        # Play chime in a separate thread to avoid blocking the UI
        def chime_thread():
            try:
                # Play a pleasant chime sound (frequency, duration)
                for i in range(3):  # 3 chimes
                    winsound.Beep(800, 200)  # 800Hz for 200ms
                    if i < 2:  # Don't sleep after the last beep
                        threading.Event().wait(0.1)  # Short pause between chimes
            except Exception:
                # Fallback to system beep if winsound fails
                print('\a')  # System bell
        
        threading.Thread(target=chime_thread, daemon=True).start()
    
    def toggle_chime(self, event):
        # Toggle chime on/off
        self.chime_enabled = not self.chime_enabled
        # Brief visual feedback by flashing the clock
        original_color = self.time_label.cget('fg')
        self.time_label.config(fg='white' if self.chime_enabled else 'gray')
        self.root.after(200, lambda: self.time_label.config(fg=original_color))
    
    def toggle_maximize(self, event):
        if not self.is_maximized:
            # Save current state
            self.normal_geometry = self.root.geometry()
            self.normal_font_size = self.font_size
            
            # Get screen dimensions
            screen_width = self.root.winfo_screenwidth()
            screen_height = self.root.winfo_screenheight()
            
            # Maximize window to full screen
            self.root.geometry(f'{screen_width}x{screen_height}+0+0')
            
            # Calculate optimal font size based on screen size
            # Use smaller percentage for better fit and readability
            optimal_font_size = min(
                int(screen_width * 0.08),   # 8% of screen width
                int(screen_height * 0.15)   # 15% of screen height
            )
            self.font_size = max(optimal_font_size, 80)  # Minimum 80px
            self.update_font()
            
            # Re-pack the label to center it in the maximized window
            self.time_label.pack_forget()
            self.time_label.pack(expand=True)
            
            self.is_maximized = True
        else:
            self.restore_normal()
    
    def restore_normal(self, event=None):
        # Reset to default settings
        self.current_size_index = 2  # Reset to 60
        self.font_size = self.font_sizes[self.current_size_index]
        self.current_font_index = self.default_font_index
        self.update_font()
        
        # Re-pack the label with normal padding
        self.time_label.pack_forget()
        self.time_label.pack(padx=20, pady=20, expand=True)
        
        # Force window to resize to content first
        self.root.geometry('')  # Reset geometry to auto-size
        self.root.update_idletasks()  # Process the geometry change
        
        # Now center the properly sized window
        self.center_window()
        self.is_maximized = False
    
    def toggle_minimize(self, event):
        # Toggle minimize/restore
        if not self.is_minimized:
            # Minimize: hide the window
            self.minimized_geometry = self.root.geometry()
            self.root.withdraw()  # Hide window
            self.is_minimized = True
            
            # Create a small restore button or use system tray approach
            self.create_restore_indicator()
        else:
            # Restore: show the window
            self.root.deiconify()  # Show window
            if self.minimized_geometry:
                self.root.geometry(self.minimized_geometry)
            self.is_minimized = False
            self.root.focus_set()
    
    def create_restore_indicator(self):
        # Create a small indicator window to restore the clock
        if hasattr(self, 'restore_window') and self.restore_window.winfo_exists():
            return
            
        self.restore_window = tk.Toplevel()
        self.restore_window.title("Clock Minimized")
        self.restore_window.configure(bg='darkgray')
        self.restore_window.attributes('-topmost', True)
        self.restore_window.geometry('120x40+10+10')
        
        restore_label = tk.Label(
            self.restore_window,
            text="Clock Hidden\nClick to restore",
            font=('Arial', 8),
            fg='white',
            bg='darkgray'
        )
        restore_label.pack(expand=True)
        
        # Click to restore
        restore_label.bind('<Button-1>', lambda e: self.toggle_minimize(e))
        self.restore_window.bind('<Button-1>', lambda e: self.toggle_minimize(e))
        
        # Auto-close restore window when main window is restored
        def check_main_window():
            if not self.is_minimized:
                try:
                    self.restore_window.destroy()
                except:
                    pass
            else:
                self.restore_window.after(1000, check_main_window)
        
        check_main_window()
    
    def run(self):
        self.root.mainloop()

if __name__ == '__main__':
    clock = TransparentClock()
    clock.run()
