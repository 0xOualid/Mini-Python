### Windows Cascading Effect ###

import tkinter as tk

class CascadingWindowApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Libraries")
        
        # Set the initial size and position of the window (Width x Height + X + Y)
        self.width = 600
        self.height = 400
        self.root.geometry(f"{self.width}x{self.height}+200+200")
        
        # Add a simple label to make it look like a mock window
        tk.Label(
            self.root, 
            text="Drag me around the screen!", 
            font=("Arial", 16)
        ).pack(expand=True)

        # Track the last known position of the window
        self.last_x = self.root.winfo_x()
        self.last_y = self.root.winfo_y()

        # Bind the '<Configure>' event (which fires when the window moves or resizes)
        self.root.bind('<Configure>', self.on_move)

    def on_move(self, event):
        # Ensure we are only tracking the main window moving, not its inner widgets
        if event.widget == self.root:
            current_x = self.root.winfo_x()
            current_y = self.root.winfo_y()

            # Calculate how far the window has moved
            distance_moved = abs(current_x - self.last_x) + abs(current_y - self.last_y)

            # THRESHOLD: How many pixels the window must move before dropping a clone.
            # Lower number = tighter, denser trail. Higher number = spaced out.
            if distance_moved > 40:  
                self.spawn_clone(self.last_x, self.last_y)
                
                # Update the last known position to the new position
                self.last_x = current_x
                self.last_y = current_y

    def spawn_clone(self, x, y):
        # Create a Toplevel window (a child of the root window)
        clone = tk.Toplevel(self.root)
        clone.title("Libraries")
        clone.geometry(f"{self.width}x{self.height}+{x}+{y}")
        
        tk.Label(
            clone, 
            text="Drag me around the screen!", 
            font=("Arial", 16),
            fg="gray"
        ).pack(expand=True)
        
        # We purposely DO NOT bind the '<Configure>' event to the clone.
        # If we did, dragging a clone would spawn more clones, causing chaos!

if __name__ == "__main__":
    # Create the main application window
    root = tk.Tk()
    app = CascadingWindowApp(root)
    
    # Start the application loop
    root.mainloop()

