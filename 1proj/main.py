import tkinter as tk
from gui.app import TaupesApp

# Lancement du jeu
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("700x550")
    app = TaupesApp(root)
    root.mainloop()
