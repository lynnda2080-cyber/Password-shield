import customtkinter as ctk
import re

# VS Code Blue Theme Colors
VS_BLUE = "#007ACC"
VS_DARK = "#1E1E1E"

ctk.set_appearance_mode("dark")

class VSCodePasswordChecker(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Task-03: Security Analyzer")
        self.geometry("500x550")
        self.configure(fg_color=VS_DARK)

        # --- UI Elements ---
        self.header = ctk.CTkLabel(self, text="Password Shield", font=("Segoe UI", 26, "bold"), text_color=VS_BLUE)
        self.header.pack(pady=20)

        # Reaction Emoji
        self.emoji_label = ctk.CTkLabel(self, text="😶", font=("Segoe UI", 80))
        self.emoji_label.pack(pady=10)

        # Password Input
        self.entry = ctk.CTkEntry(self, placeholder_text="Type password...", width=350, 
                                  height=40, show="*", border_color=VS_BLUE)
        self.entry.pack(pady=15)
        self.entry.bind("<KeyRelease>", self.evaluate_password)

        # Strength Meter
        self.progress = ctk.CTkProgressBar(self, width=350, progress_color=VS_BLUE)
        self.progress.set(0)
        self.progress.pack(pady=10)

        self.status_label = ctk.CTkLabel(self, text="Strength: Unknown", font=("Segoe UI", 14, "italic"))
        self.status_label.pack()

        # --- Requirements Checklist ---
        self.checks = {
            "len": self.create_step("At least 8 characters"),
            "case": self.create_step("Upper & Lowercase"),
            "num": self.create_step("Contains numbers"),
            "spec": self.create_step("Special characters")
        }

    def create_step(self, text):
        label = ctk.CTkLabel(self, text=f"○ {text}", font=("Consolas", 13), text_color="#CCCCCC")
        label.pack(anchor="w", padx=85, pady=3)
        return label

    def evaluate_password(self, event=None):
        pwd = self.entry.get()
        score = 0
        
        # Validation Logic
        results = {
            "len": len(pwd) >= 8,
            "case": bool(re.search(r"[a-z]", pwd) and re.search(r"[A-Z]", pwd)),
            "num": bool(re.search(r"\d", pwd)),
            "spec": bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", pwd))
        }

        for key, passed in results.items():
            if passed:
                score += 1
                self.checks[key].configure(text=f"● {self.checks[key].cget('text')[2:]}", text_color=VS_BLUE)
            else:
                self.checks[key].configure(text=f"○ {self.checks[key].cget('text')[2:]}", text_color="#CCCCCC")

        self.update_ui(score)

    def update_ui(self, score):
        self.progress.set(score / 4)
        
        # Emoji and Text feedback
        feedback = {
            0: ("😶", "None", "#888888"),
            1: ("😟", "Weak", "#FF4444"),
            2: ("😐", "Fair", "#FFAA00"),
            3: ("😊", "Good", "#00AACC"),
            4: ("😎", "Ultra Secure", "#55FF55")
        }
        
        emoji, text, color = feedback[score]
        self.emoji_label.configure(text=emoji)
        self.status_label.configure(text=f"Status: {text}", text_color=color)
        if score > 0:
            self.progress.configure(progress_color=color if score < 4 else VS_BLUE)

if __name__ == "__main__":
    app = VSCodePasswordChecker()
    app.mainloop()