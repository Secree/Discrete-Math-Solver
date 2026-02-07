import tkinter as tk
from tkinter import ttk
import OneForAll as deku
import Permunation1 as pn
import CoinToss as ct
import CramerRule as cr


class MHA:
    def __init__(self):
        self.root = tk.Tk()
        self.root.geometry('1000x600')
        self.root.configure(bg='#ADD8E6')
        self.root.resizable(False, False)
        self.root.title('JJ')
        self.title = tk.Label()
        self.title2 = tk.Label()
        self.title3 = tk.Label()
        self.button1 = tk.Label()
        self.button2 = tk.Label()
        self.button3 = tk.Label()
        self.button4 = tk.Label()
        self.exit_button = tk.Label()
        self.is_running = False
        self.permutation_app_instance = None
        self.coin_app_instance = None
        self.cramer_app_instance = None

    def menu(self):
        self.title = tk.Label(self.root, text="Welcome to our GUI, J&J", font=('Courier', 30), bg='#ADD8E6')
        self.title.pack(padx=30, pady=30)

        self.title2 = tk.Label(self.root, text='"A Project in OOP & DM"', font=('Raleway', 10), bg='#ADD8E6')
        self.title2.pack()

        self.title3 = tk.Label(self.root, text="Choose What You Want:", font=('Courier', 20), bg='#ADD8E6')
        self.title3.pack(padx=30, pady=30)

        self.button1 = tk.Button(self.root, text="Cramer's Rule",
                                 height=3,
                                 width=40,
                                 font=("Playfair", 13),
                                 bg='#ADD8E6',
                                 command=lambda: self.run_cramer_code())
        self.button1.pack()

        self.button2 = tk.Button(self.root, text="Permutation and Combination",
                                 height=3,
                                 width=40,
                                 font=("Playfair", 13),
                                 bg='#ADD8E6',
                                 command=lambda: self.run_permu_code())
        self.button2.pack()

        self.button3 = tk.Button(self.root, text="Game of Probability",
                                 height=3, width=40,
                                 font=("Playfair", 13),
                                 bg='#ADD8E6',
                                 command=lambda: self.run_coin_code())
        self.button3.pack()

        self.button4 = tk.Button(self.root, text="Linear Function and Discrete Time Signals",
                                 height=3,
                                 width=40,
                                 font=("Playfair", 13),
                                 bg='#ADD8E6')
        self.button4.pack()

        self.exit_button = tk.Button(self.root, text="Exit",
                                     height=1,
                                     width=8,
                                     bg='#ADD8E6',
                                     command=lambda: self.root.quit())
        self.exit_button.pack(ipadx=5, ipady=5, expand=True)

        self.back_button = tk.Button(self.root, text="Back",
                                     height=1,
                                     width=8,
                                     bg='#ADD8E6',
                                     command=lambda: self.back())
        self.back_button.pack(ipadx=5, ipady=5, expand=True)
        self.back_button.pack_forget()
        self.back_button.place(relx=0.9, rely=0.9, anchor="center")

        self.start_mainloop()

    def run_cramer_code(self):
        if self.cramer_app_instance is None:
            self.AllforOne()
            self.cramer_app_instance = cr.Cramer_run(self.root)
        else:
            self.cramer_app_instance.root.lift()

    def destroy_cramer_code(self):
        if self.cramer_app_instance:
            self.cramer_app_instance.destroy_all()
            self.cramer_app_instance = None


    def run_permu_code(self):
        if self.permutation_app_instance is None:
            self.AllforOne()
            self.permutation_app_instance = pn.PermutationCombinationApp(self.root)
        else:
            self.permutation_app_instance.root.lift()

    def destroy_permu_code(self):
        if self.permutation_app_instance:
            self.permutation_app_instance.destroy_all()
            self.permutation_app_instance = None

    def run_coin_code(self):
        if self.coin_app_instance is None:
            self.AllforOne()
            self.coin_app_instance = ct.CoinTossGame(self.root)
        else:
            self.coin_app_instance.root.lift()

    def destroy_coin_code(self):
        if self.coin_app_instance:
            self.coin_app_instance.destroy_all()
            self.coin_app_instance = None

    def start_mainloop(self):
        if not self.is_running:
            self.is_running = True
            self.root.after(100, self.check_mainloop)  # Check the mainloop status periodically
            self.root.mainloop()

    def check_mainloop(self):
        if self.is_running:
            self.root.after(100, self.check_mainloop)  # Check again after 100 milliseconds

    def AllforOne(self):
        self.title.destroy()
        self.title2.destroy()
        self.title3.destroy()
        self.button1.destroy()
        self.button2.destroy()
        self.button3.destroy()
        self.button4.destroy()
        self.exit_button.destroy()


    def back(self):
        self.destroy_cramer_code()
        self.destroy_permu_code()
        self.destroy_coin_code()
        self.exit_button.destroy()
        self.AllforOne()
        self.menu()


mina = MHA()
mina.menu()


