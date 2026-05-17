# import tkinter as tk
# from tkinter import font as tkfont

# # --- COLOR PALETTE ---
# BG_COLOR = "#F4F4F4"         # Light grey background
# PURPLE = "#4A154B"           # Top bar and primary branding purple
# YELLOW = "#FFCC00"           # Accent yellow for buttons/borders
# TEXT_DARK = "#111111"        # Main body text color
# TEXT_MUTED = "#333333"       # Subtitles/Descriptions

# class UnityApp(tk.Tk):
#     def __init__(self):
#         super().__init__()
        
#         # Window Configuration
#         self.title("Unity App")
#         self.geometry("900x500")
#         self.configure(bg=BG_COLOR)
        
#         # Custom Font Definitions
#         self.title_font = tkfont.Font(family="Helvetica", size=28, weight="bold", italic=True)
#         self.hub_title_font = tkfont.Font(family="Helvetica", size=20, weight="bold")
#         self.desc_font = tkfont.Font(family="Helvetica", size=11)
#         self.btn_font = tkfont.Font(family="Helvetica", size=10, weight="bold")
#         self.logo_font = tkfont.Font(family="Helvetica", size=12, weight="bold")

#         self.create_top_bar()
#         self.create_header()
#         self.create_hubs_container()

#     def create_top_bar(self):
#         """Creates the purple window control accent line at the top."""
#         top_bar = tk.Frame(self, bg=PURPLE, height=35)
#         top_bar.pack(fill=tk.X, side=tk.TOP)
#         top_bar.pack_propagate(False)
        
#         # Simulated window controls (Minimize, Maximize, Close)
#         controls_frame = tk.Frame(top_bar, bg=PURPLE)
#         controls_frame.pack(side=tk.RIGHT, padx=10)
        
#         for symbol in ["—", "⬜", "✕"]:
#             lbl = tk.Label(controls_frame, text=symbol, fg="white", bg=PURPLE, font=("Arial", 10), padx=8)
#             lbl.pack(side=tk.LEFT)

#     def create_header(self):
#         """Creates the welcome text area and mini logo branding."""
#         header_frame = tk.Frame(self, bg=BG_COLOR)
#         header_frame.pack(fill=tk.X, padx=50, pady=(30, 10))
        
#         # Welcome Greeting
#         welcome_lbl = tk.Label(header_frame, text="Hello, User!", fg=TEXT_DARK, bg=BG_COLOR, font=self.title_font)
#         welcome_lbl.pack(side=tk.LEFT)
        
#         # Mini Branding Element (Right corner)
#         logo_frame = tk.Frame(header_frame, bg=BG_COLOR)
#         logo_frame.pack(side=tk.RIGHT)
        
#         logo_icon = tk.Label(logo_frame, text="(—)", fg=PURPLE, bg=BG_COLOR, font=("Helvetica", 16, "bold"))
#         logo_icon.pack()
#         logo_text = tk.Label(logo_frame, text="Unity App", fg=TEXT_DARK, bg=BG_COLOR, font=self.logo_font)
#         logo_text.pack()

#     def create_hubs_container(self):
#         """Creates the grid housing both the Aid Hub and Learn Hub panels."""
#         container = tk.Frame(self, bg=BG_COLOR)
#         container.pack(fill=tk.BOTH, expand=True, padx=50, pady=(10, 40))
        
#         # Configure columns to share width equally
#         container.columnconfigure(0, weight=1, uniform="group1")
#         container.columnconfigure(1, weight=1, uniform="group1")
#         container.rowconfigure(0, weight=1)

#         # --- PANEL 1: AID HUB ---
#         # Left card features a thin black/dark default border
#         aid_card = tk.Frame(container, bg="white", highlightbackground="black", highlightthickness=2, bd=0)
#         aid_card.grid(row=0, column=0, padx=(0, 20), sticky="nsew")
#         self.populate_hub_card(
#             parent=aid_card,
#             icon_text="✋",  # Simulated Hand Icon
#             icon_color=YELLOW,
#             title="Aid Hub",
#             description="Give or recieve essential aid in\nyour community",
#             action_command=self.enter_aid_hub
#         )

#         # --- PANEL 2: LEARN HUB ---
#         # Right card features a highlighted yellow border
#         learn_card = tk.Frame(container, bg="white", highlightbackground=YELLOW, highlightthickness=2, bd=0)
#         learn_card.grid(row=0, column=1, padx=(20, 0), sticky="nsew")
#         self.populate_hub_card(
#             parent=learn_card,
#             icon_text="🎓",  # Simulated Graduation Cap Icon
#             icon_color=PURPLE,
#             title="Learn Hub",
#             description="Explore Nigerian history, facts\nand test your knowledge.",
#             action_command=self.enter_learn_hub
#         )

#     def populate_hub_card(self, parent, icon_text, icon_color, title, description, action_command):
#         """Generates standard inner components for a Hub option card."""
#         # Vertical spacing allocation inside card
#         parent.rowconfigure(0, weight=3) # Icon space
#         parent.rowconfigure(1, weight=1) # Title space
#         parent.rowconfigure(2, weight=2) # Description space
#         parent.rowconfigure(3, weight=2) # Button space
#         parent.columnconfigure(0, weight=1)

#         # Vector Icon placeholder
#         icon_lbl = tk.Label(parent, text=icon_text, fg=icon_color, bg="white", font=("Arial", 40))
#         icon_lbl.grid(row=0, column=0, sticky="s", pady=(20, 5))

#         # Title
#         title_lbl = tk.Label(parent, text=title, fg=TEXT_DARK, bg="white", font=self.hub_title_font)
#         title_lbl.grid(row=1, column=0, sticky="n")

#         # Description text block
#         desc_lbl = tk.Label(parent, text=description, fg=TEXT_MUTED, bg="white", font=self.desc_font, justify=tk.CENTER)
#         desc_lbl.grid(row=2, column=0, sticky="n", padx=30)

#         # CTA Interactive Button
#         btn = tk.Button(
#             parent, 
#             text="Enter Hub", 
#             bg=YELLOW, 
#             fg=TEXT_DARK, 
#             activebackground="#E6B800",
#             font=self.btn_font, 
#             bd=2, 
#             relief="solid", 
#             padx=25, 
#             pady=6,
#             command=action_command
#         )
#         btn.grid(row=3, column=0, sticky="n", pady=(0, 20))

#     # --- ROUTING ACTIONS ---
#     def enter_aid_hub(self):
#         print("Navigation triggered: Rerouting user to Aid Dashboard...")

#     def enter_learn_hub(self):
#         print("Navigation triggered: Initializing flashcard stack for Learn Hub...")

# if __name__ == "__main__":
#     app = UnityApp()
#     app.mainloop()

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