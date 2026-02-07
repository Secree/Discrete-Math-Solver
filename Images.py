import tkinter as tk
import pygame.mixer
import Permunation as pn
import CoinToss as ct
import CramerRule as cr
import Linear as lr
from PIL import Image, ImageTk
from moviepy.editor import *
import time

import matplotlib




class MHA:
    def __init__(self):
        self.root = tk.Tk()
        self.root.geometry('1500x800')
        self.root.configure(bg='#ADD8E6')
        self.root.resizable(False,False)
        self.root.title('Project in OOP/DM - ST.JJ')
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
        self.linear_app_instance = None
        self.music_play = False
        self.login_btn1 = tk.PhotoImage(file="Button1.png")
        self.login_btn2 = tk.PhotoImage(file="Button2.png")
        self.login_btn3 = tk.PhotoImage(file="Button3.png")
        self.login_btn4 = tk.PhotoImage(file="Button4.png")
        self.login_btn_exit = tk.PhotoImage(file="Exit.png")
        self.login_btn_back = tk.PhotoImage(file="Back.png")

    def play_music_menu(self):
        pygame.mixer.init()
        pygame.mixer.music.load("Zelda.mp3")
        pygame.mixer.music.play()

    def play_music_cramer(self):
        pygame.mixer.init()
        pygame.mixer.music.load("Deltarune.mp3")
        pygame.mixer.music.play()

    def play_music_permunation(self):
        pygame.mixer.init()
        pygame.mixer.music.load("Deltarune.mp3")
        pygame.mixer.music.play()

    def play_music_probability(self):
        pygame.mixer.init()
        pygame.mixer.music.load("Deltarune.mp3")
        pygame.mixer.music.play()

    def play_music_Linear(self):
        pygame.mixer.init()
        pygame.mixer.music.load("Deltarune.mp3")
        pygame.mixer.music.play()




    def menu(self):
        text_color = "white"
        image = Image.open("BG.jpg")
        self.bg = ImageTk.PhotoImage(image)

        self.canvas1 = tk.Canvas(self.root, width=400, height=400, bg="white")
        self.canvas1.pack(fill="both", expand=True)

        # Display image
        self.canvas1.create_image(0, 0, image=self.bg, anchor="nw")

        # Create and display text labels
        welcome_text = "Welcome to the Saint JJ Discrete Math Solver"
        additional_text = "Choose what you want:"

        self.canvas1.create_text(750, 90, text=welcome_text,
                                 font=('Roman', 30), fill=text_color,
                                 anchor="center", justify="center", width=400)

        self.canvas1.create_text(750, 330, text=additional_text,
                                 font=('Fixedsys', 20, 'bold'), fill=text_color,
                                 anchor="center", justify="center", width=400)
        self.play_music_menu()



        self.login_btn1 = tk.PhotoImage(file="Button1.png")
        self.login_btn2 = tk.PhotoImage(file="Button2.png")
        self.login_btn3 = tk.PhotoImage(file="Button3.png")
        self.login_btn4 = tk.PhotoImage(file="Button4.png")
        self.login_btn_exit = tk.PhotoImage(file="Exit.png")
        self.login_btn_back = tk.PhotoImage(file="Back.png")



        self.button1 = tk.Button(self.root, text="Cramer's Rule",
                                 command=lambda: self.run_cramer_code(), image=self.login_btn1,borderwidth=0,
                                 highlightthickness=0)
        self.button1.pack()

        self.button2 = tk.Button(self.root, text="Permutation and Combination",
                                 command=lambda: self.run_permu_code(), image=self.login_btn2, borderwidth=0,
                                 highlightthickness=0)
        self.button2.pack()

        self.button3 = tk.Button(self.root, text="Game of Probability",
                                 command=lambda: self.run_coin_code(), image=self.login_btn3, borderwidth=0,
                                 highlightthickness=0)
        self.button3.pack()

        self.button4 = tk.Button(self.root, text="Linear Function and Discrete Time Signals",
                                 command=lambda: self.run_linear_code(), image=self.login_btn4, borderwidth=0,
                                 highlightthickness=0)
        self.button4.pack()

        self.exit_button = tk.Button(self.root, text="Exit",
                                     command=lambda: self.root.quit(), image=self.login_btn_exit,
                                     borderwidth=0, highlightthickness=0)
        self.exit_button.pack(ipadx=5, ipady=5, expand=True)

        self.back_button = tk.Button(self.root, text="Back",
                                     command=lambda: self.back(), image=self.login_btn_back, borderwidth=0,
                                     highlightthickness=0)


        self.button1.place(relx=0.36, rely=0.58, anchor="center",)
        self.button2.place(relx=0.66, rely=0.58, anchor="center")
        self.button3.place(relx=0.36, rely=0.78, anchor="center")
        self.button4.place(relx=0.66, rely=0.78, anchor="center")
        self.exit_button.place(relx=0.511, rely=0.93, anchor="center")


        self.root.attributes("-toolwindow",True)
        self.start_mainloop()

    def scroll_background(self, canvas, bg_image):
        position = 0

        def background():
            nonlocal position
            canvas.delete("all")
            canvas.create_image(position, 0, image=bg_image, anchor="nw")
            canvas.create_image(bg_image.width() + position, 0, image=bg_image, anchor="nw")
            position -= 5
            if abs(position) > bg_image.width():
                position = 0

        def update():
            background()
            self.root.after(60, update)

        update()

    def run_cramer_code(self):
        if self.cramer_app_instance is None:
            self.AllforOne()
            self.cramer_app_instance = cr.Cramer_run(self.root)
            self.back_button.place(relx=0.93, rely=0.93, anchor="center")
            self.play_music_cramer()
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
            self.back_button.place(relx=0.93, rely=0.93, anchor="center")
            self.play_music_permunation()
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
            self.back_button.place(relx=0.93, rely=0.93, anchor="center")
            self.play_music_probability()
        else:
            self.coin_app_instance.root.lift()

    def destroy_coin_code(self):
        if self.coin_app_instance:
            self.coin_app_instance.destroy_all()
            self.coin_app_instance = None

    def run_linear_code(self):
        if self.linear_app_instance is None:
            self.AllforOne()
            self.linear_app_instance = lr.Yukihira(self.root)
            self.back_button.place(relx=0.93, rely=0.93, anchor="center")
            self.play_music_probability()
        else:
            self.linear_app_instance.root.lift()

    def destroy_linear_code(self):
        if self.linear_app_instance:
            self.linear_app_instance.destroy_all()
            self.linear_app_instance = None


    def start_mainloop(self):
        if not self.is_running:
            self.is_running = True
            self.root.after(100, self.check_mainloop)  # Check the mainloop status periodically
            self.root.mainloop()

    def check_mainloop(self):
        if self.is_running:
            self.root.after(100, self.check_mainloop)  # Check again after 100 milliseconds

    def AllforOne(self):
        self.canvas1.destroy()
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
        self.destroy_linear_code()
        self.exit_button.destroy()
        self.AllforOne()
        self.menu()


mina = MHA()

mina.menu()