import tkinter as tk
import pygame.mixer
import Permunation as pn
import CoinToss as ct
import CramerRule as cr
from PIL import Image, ImageTk




class MHA:
    def __init__(self):
        self.root = tk.Tk()
        self.root.geometry('1000x600')
        self.root.configure(bg='#ADD8E6')
        self.root.resizable(False,False)
        self.root.title('CounterStrike Extreme')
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
        self.music_play = False

    def play_music_menu(self):
        pygame.mixer.init()
        pygame.mixer.music.load("Zelda.mp3")
        pygame.mixer.music.play()




    def menu(self):
        text_color = "white"
        image = Image.open("123.jpg")
        self.bg = ImageTk.PhotoImage(image)

        self.canvas1 = tk.Canvas(self.root, width=400, height=400, bg="white")
        self.canvas1.pack(fill="both", expand=True)

        # Display image
        self.canvas1.create_image(0, 0, image=self.bg, anchor="nw")

        # Create and display text labels
        welcome_text = ""
        additional_text = ""

        self.canvas1.create_text(500, 90, text=welcome_text,
                                 font=('Roman', 30), fill=text_color,
                                 anchor="center", justify="center", width=400)

        self.canvas1.create_text(500, 250, text=additional_text,
                                 font=('Fixedsys', 20, 'bold'), fill=text_color,
                                 anchor="center", justify="center", width=400)
        self.play_music_menu()




        button_design = {
            "height": 2,
            "width": 40,
            "font": ("Poor Richard", 13),
            "bg": "#2c409c",  # Background color
            "fg": "black",  # Foreground (text) color
            "activebackground": "#2980b9",  # Background color when the button is clicked
            "highlightbackground": "white",  # Background color when focused
        }

        button_design2 = {
            "height": 1,
            "width": 7,
            "font": ("Roman", 13, "bold"),
            "bg": "#2c409c",  # Background color
            "fg": "black",  # Foreground (text) color
            "activebackground": "#2980b9",  # Background color when the button is clicked
            "highlightbackground": "white",  # Background color when focused
        }

        button_design3 = {
            "height": 1,
            "width": 8,
            "font": ("Roman", 13, "bold"),
            "bg": "#2c409c",  # Background color
            "fg": "black",  # Foreground (text) color
            "activebackground": "#2980b9",  # Background color when the button is clicked
            "highlightbackground": "white",  # Background color when focused
        }




        self.start_mainloop()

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
        self.exit_button.destroy()
        self.AllforOne()
        self.menu()




mina = MHA()
mina.menu()

