import tkinter as tk
from tkinter import font as tkfont

# --- COLOR PALETTE ---
BG_COLOR = "#F4F4F4"         # Light grey background
PURPLE = "#4A154B"           # Top bar and primary branding purple
YELLOW = "#FFCC00"           # Accent yellow for buttons/borders
TEXT_DARK = "#111111"        # Main body text color
TEXT_MUTED = "#333333"       # Subtitles/Descriptions

class UnityApp(tk.Tk):
    def __init__(self):
        super().__init__()
        
        # Window Configuration
        self.title("Unity App")
        self.geometry("900x500")
        self.configure(bg=BG_COLOR)
        
        # Custom Font Definitions
        self.title_font = tkfont.Font(family="Helvetica", size=28, weight="bold", italic=True)
        self.hub_title_font = tkfont.Font(family="Helvetica", size=20, weight="bold")
        self.desc_font = tkfont.Font(family="Helvetica", size=11)
        self.btn_font = tkfont.Font(family="Helvetica", size=10, weight="bold")
        self.logo_font = tkfont.Font(family="Helvetica", size=12, weight="bold")

        self.create_top_bar()
        self.create_header()
        self.create_hubs_container()

    def create_top_bar(self):
        """Creates the purple window control accent line at the top."""
        top_bar = tk.Frame(self, bg=PURPLE, height=35)
        top_bar.pack(fill=tk.X, side=tk.TOP)
        top_bar.pack_propagate(False)
        
        # Simulated window controls (Minimize, Maximize, Close)
        controls_frame = tk.Frame(top_bar, bg=PURPLE)
        controls_frame.pack(side=tk.RIGHT, padx=10)
        
        for symbol in ["—", "⬜", "✕"]:
            lbl = tk.Label(controls_frame, text=symbol, fg="white", bg=PURPLE, font=("Arial", 10), padx=8)
            lbl.pack(side=tk.LEFT)

    def create_header(self):
        """Creates the welcome text area and mini logo branding."""
        header_frame = tk.Frame(self, bg=BG_COLOR)
        header_frame.pack(fill=tk.X, padx=50, pady=(30, 10))
        
        # Welcome Greeting
        welcome_lbl = tk.Label(header_frame, text="Hello, User!", fg=TEXT_DARK, bg=BG_COLOR, font=self.title_font)
        welcome_lbl.pack(side=tk.LEFT)
        
        # Mini Branding Element (Right corner)
        logo_frame = tk.Frame(header_frame, bg=BG_COLOR)
        logo_frame.pack(side=tk.RIGHT)
        
        logo_icon = tk.Label(logo_frame, text="(—)", fg=PURPLE, bg=BG_COLOR, font=("Helvetica", 16, "bold"))
        logo_icon.pack()
        logo_text = tk.Label(logo_frame, text="Unity App", fg=TEXT_DARK, bg=BG_COLOR, font=self.logo_font)
        logo_text.pack()

    def create_hubs_container(self):
        """Creates the grid housing both the Aid Hub and Learn Hub panels."""
        container = tk.Frame(self, bg=BG_COLOR)
        container.pack(fill=tk.BOTH, expand=True, padx=50, pady=(10, 40))
        
        # Configure columns to share width equally
        container.columnconfigure(0, weight=1, uniform="group1")
        container.columnconfigure(1, weight=1, uniform="group1")
        container.rowconfigure(0, weight=1)

        # --- PANEL 1: AID HUB ---
        # Left card features a thin black/dark default border
        aid_card = tk.Frame(container, bg="white", highlightbackground="black", highlightthickness=2, bd=0)
        aid_card.grid(row=0, column=0, padx=(0, 20), sticky="nsew")
        self.populate_hub_card(
            parent=aid_card,
            icon_text="✋",  # Simulated Hand Icon
            icon_color=YELLOW,
            title="Aid Hub",
            description="Give or recieve essential aid in\nyour community",
            action_command=self.enter_aid_hub
        )

        # --- PANEL 2: LEARN HUB ---
        # Right card features a highlighted yellow border
        learn_card = tk.Frame(container, bg="white", highlightbackground=YELLOW, highlightthickness=2, bd=0)
        learn_card.grid(row=0, column=1, padx=(20, 0), sticky="nsew")
        self.populate_hub_card(
            parent=learn_card,
            icon_text="🎓",  # Simulated Graduation Cap Icon
            icon_color=PURPLE,
            title="Learn Hub",
            description="Explore Nigerian history, facts\nand test your knowledge.",
            action_command=self.enter_learn_hub
        )

    def populate_hub_card(self, parent, icon_text, icon_color, title, description, action_command):
        """Generates standard inner components for a Hub option card."""
        # Vertical spacing allocation inside card
        parent.rowconfigure(0, weight=3) # Icon space
        parent.rowconfigure(1, weight=1) # Title space
        parent.rowconfigure(2, weight=2) # Description space
        parent.rowconfigure(3, weight=2) # Button space
        parent.columnconfigure(0, weight=1)

        # Vector Icon placeholder
        icon_lbl = tk.Label(parent, text=icon_text, fg=icon_color, bg="white", font=("Arial", 40))
        icon_lbl.grid(row=0, column=0, sticky="s", pady=(20, 5))

        # Title
        title_lbl = tk.Label(parent, text=title, fg=TEXT_DARK, bg="white", font=self.hub_title_font)
        title_lbl.grid(row=1, column=0, sticky="n")

        # Description text block
        desc_lbl = tk.Label(parent, text=description, fg=TEXT_MUTED, bg="white", font=self.desc_font, justify=tk.CENTER)
        desc_lbl.grid(row=2, column=0, sticky="n", padx=30)

        # CTA Interactive Button
        btn = tk.Button(
            parent, 
            text="Enter Hub", 
            bg=YELLOW, 
            fg=TEXT_DARK, 
            activebackground="#E6B800",
            font=self.btn_font, 
            bd=2, 
            relief="solid", 
            padx=25, 
            pady=6,
            command=action_command
        )
        btn.grid(row=3, column=0, sticky="n", pady=(0, 20))

    # --- ROUTING ACTIONS ---
    def enter_aid_hub(self):
        print("Navigation triggered: Rerouting user to Aid Dashboard...")

    def enter_learn_hub(self):
        print("Navigation triggered: Initializing flashcard stack for Learn Hub...")

if __name__ == "__main__":
    app = UnityApp()
    app.mainloop()