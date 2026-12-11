import customtkinter as ctk
from . import editor
import subprocess



def main():
    ctk.set_appearance_mode("system")
    root = ctk.CTk()
    root.geometry("800x600")
    root.title("Hex Editor")
    mainbox = ctk.CTkTextbox(master=root, font=("Courier", 14), wrap="none")
    mainbox.pack(expand=True, fill="both", padx=15, pady=15)
    def save_file():
        filename = "~/\"Hex Editor\"/hex"
        editor.edit((mainbox.get('0.0', 'end-1c').replace('\n', '')), filename)
        subprocess.run(["chmod","+x",filename])
    saveButton = ctk.CTkButton(master=root, text="Save", command=save_file)
    saveButton.pack(pady=(15, 0), padx=15, anchor="w")
    root.mainloop()