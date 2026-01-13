import customtkinter as ctk
from deep_translator import GoogleTranslator
from translate import Translator as SimpleTranslator 

# 1. Setup the Look (Modern "Panda" Style)
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class TranslatorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Config
        self.title("Clan Global Translator")
        self.geometry("500x500")

        # UI Header
        self.label = ctk.CTkLabel(self, text="Global Clan Translator", font=("Arial", 20))
        self.label.pack(pady=20)

        # Input Box (Paste Hindi/Indonesian here)
        self.input_text = ctk.CTkTextbox(self, width=400, height=120)
        self.input_text.pack(pady=10)

        # Button
        self.btn = ctk.CTkButton(self, text="Translate", command=self.run_translation)
        self.btn.pack(pady=20)

        # Output Box (English Result)
        self.output_text = ctk.CTkTextbox(self, width=400, height=120, fg_color="#2b2b2b")
        self.output_text.pack(pady=10)

    def run_translation(self):
        # Get text from box
        user_input = self.input_text.get("1.0", "end-1c")
        
        try:
            # Primary Translator (Handles Hinglish/Slang)
            result = GoogleTranslator(source='auto', target='en').translate(user_input)
            
            # Show in bottom box
            self.output_text.delete("1.0", "end")
            self.output_text.insert("1.0", result)
        except:
            # Backup Translator
            backup = SimpleTranslator(to_lang="en")
            result = backup.translate(user_input)
            self.output_text.delete("1.0", "end")
            self.output_text.insert("1.0", result)

# Start the App
if __name__ == "__main__":
    app = TranslatorApp()
    app.mainloop()