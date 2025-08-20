import tkinter as tk
from tkinter import ttk
from src.damage_calculator import DamageCalculator

class DamageCalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Blue Archive Damage Calculator")

        window = tk.Tk()
        window.title("Blue Archive Damage Calculator")