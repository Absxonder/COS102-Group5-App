import tkinter as tk

class SplashApp(tk.Tk):
    def __init__(self):
        """
        Initializes the splash screen window.
        Fulfills the OOP '__init__' requirement.
        """
        super().__init__()
        
        # Configure window dimensions and background color
        self.geometry("800x450")
        self.configure(bg="#f7f7f7")
        
        # Remove the default Windows/Mac OS title bar to match the custom design
        self.overrideredirect(True)
        
        # Call core UI building methods
        self.build_custom_title_bar()
        self.build_splash_content()
        self.center_window()
        
        # Schedule the transition to the main app
        self.transition_to_main()

    def build_custom_title_bar(self):
        """Builds the dark purple custom title bar seen in the design."""
        title_bar = tk.Frame(self, bg="#490d52", relief="flat", bd=0, height=30)
        title_bar.pack(fill="x", side="top")
        
        # Window control buttons (Close, Maximize, Minimize)
        close_btn = tk.Button(title_bar, text="✕", bg="#490d52", fg="white", 
                              activebackground="#e81123", activeforeground="white",
                              bd=0, font=("Arial", 12), command=self.destroy)
        close_btn.pack(side="right", padx=5, pady=2)
        
        max_btn = tk.Button(title_bar, text="▢", bg="#490d52", fg="white", 
                            activebackground="#6b217a", bd=0, font=("Arial", 12))
        max_btn.pack(side="right", padx=5, pady=2)
        
        min_btn = tk.Button(title_bar, text="—", bg="#490d52", fg="white", 
                            activebackground="#6b217a", bd=0, font=("Arial", 12))
        min_btn.pack(side="right", padx=5, pady=2)

    def build_splash_content(self):
        """Builds the logo and text in the center of the screen."""
        content_frame = tk.Frame(self, bg="#f7f7f7")
        content_frame.pack(expand=True)
        
        # Draw the logo using Canvas (avoids missing image file errors)
        canvas = tk.Canvas(content_frame, width=200, height=120, bg="#f7f7f7", highlightthickness=0)
        canvas.pack(pady=(0, 15))
        
        # Left 'C' shape (Dark Purple)
        canvas.create_arc(30, 20, 110, 100, start=60, extent=240, 
                          style="arc", outline="#490d52", width=18)
        
        # Right 'C' shape (Dark Purple)
        canvas.create_arc(90, 20, 170, 100, start=240, extent=240, 
                          style="arc", outline="#490d52", width=18)
        
        # Center link (Yellow)
        canvas.create_line(65, 60, 135, 60, fill="#ffc815", width=16, capstyle="round")

        # App Title
        title_label = tk.Label(content_frame, text="Unity App", font=("Segoe UI", 36, "bold"), 
                               bg="#f7f7f7", fg="#0d030e")
        title_label.pack()
        
        # Subtitle / Slogan
        slogan_label = tk.Label(content_frame, text='"Peace starts from sharing"', 
                                font=("Segoe UI", 16, "italic"), bg="#f7f7f7", fg="#333333")
        slogan_label.pack(pady=(5, 0))

    def center_window(self):
        """Calculates screen dimensions to center the 800x450 window perfectly."""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')

    def transition_to_main(self):
        """Simulates loading the main hub after the splash screen completes."""
        # This uses Tkinter's 'after' method to wait 3000ms (3 seconds) 
        # You will eventually replace self.destroy with a method that calls your Main Hub class
        print("Loading dependencies... Ready to launch main app.")
        # self.after(3000, self.destroy) 

if __name__ == "__main__":
    app = SplashApp()
    app.mainloop()