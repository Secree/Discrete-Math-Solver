import tkinter as tk
try:
    import pygame
except ImportError:
    import pygame_ce as pygame
import Permunation as pn
import CoinToss as ct
import CramerRule as cr
import Linear as ln
from PIL import Image, ImageTk
import cv2




class MHA:
    def __init__(self):
        self.root = tk.Tk()
        self.root.geometry('1500x800')
        self.root.configure(bg='#ADD8E6')
        self.root.resizable(False,False)
        self.root.title('St.JJ')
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
        self.video_cap = None
        self.video_label = None
        self.video_running = False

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

    def play_video(self, video_path="Dragon_resized.mp4"):
        """Play video in a tkinter window"""
        try:
            self.video_cap = cv2.VideoCapture(video_path)
            if not self.video_cap.isOpened():
                print(f"Could not open video: {video_path}")
                return
            
            self.video_running = True
            self.video_label = tk.Label(self.root)
            self.video_label.place(x=0, y=0, width=1500, height=800)
            self.update_video_frame()
        except Exception as e:
            print(f"Error playing video: {e}")

    def update_video_frame(self):
        """Update video frame in tkinter"""
        if not self.video_running or self.video_cap is None:
            return
        
        ret, frame = self.video_cap.read()
        if ret:
            # Convert frame from BGR to RGB
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            # Resize frame to fill the entire window
            frame = cv2.resize(frame, (1500, 800))
            # Convert to PIL Image
            img = Image.fromarray(frame)
            # Convert to ImageTk
            imgtk = ImageTk.PhotoImage(image=img)
            # Update label
            self.video_label.imgtk = imgtk
            self.video_label.configure(image=imgtk)
            # Schedule next frame update (approximately 30 FPS)
            self.root.after(33, self.update_video_frame)
        else:
            # Video ended, restart or stop
            self.stop_video()
            self.show_menu_content()

    def stop_video(self):
        """Stop video playback"""
        self.video_running = False
        if self.video_cap is not None:
            self.video_cap.release()
            self.video_cap = None
        if self.video_label is not None:
            self.video_label.destroy()
            self.video_label = None

    def show_menu_content(self):
        """Show the main menu content after video"""
        text_color = "white"
        image = Image.open("BG.jpg")
        self.bg = ImageTk.PhotoImage(image)

        self.canvas1 = tk.Canvas(self.root, width=500, height=400, bg="white")
        self.canvas1.pack(fill="both", expand=True)

        # Display image
        self.canvas1.create_image(0, 0, image=self.bg, anchor="nw")

        # Create and display text labels
        welcome_text = "Welcome to the Saint JJ Discrete Math Solver"
        additional_text = "Choose what you want:"

        self.canvas1.create_text(750, 90, text=welcome_text,
                                 font=('Roman', 30), fill=text_color,
                                 anchor="center", justify="center", width=400)

        self.canvas1.create_text(750, 250, text=additional_text,
                                 font=('Fixedsys', 20, 'bold'), fill=text_color,
                                 anchor="center", justify="center", width=400)
        self.play_music_menu()
        self.create_menu_buttons()

    def create_menu_buttons(self):
        """Create menu buttons"""
        button_design = {
            "height": 2,
            "width": 40,
            "font": ("Poor Richard", 13),
            "bg": "#2c409c",
            "fg": "black",
            "activebackground": "#2980b9",
            "highlightbackground": "white",
        }

        button_design2 = {
            "height": 1,
            "width": 7,
            "font": ("Roman", 13, "bold"),
            "bg": "#2c409c",
            "fg": "black",
            "activebackground": "#2980b9",
            "highlightbackground": "white",
        }

        button_design3 = {
            "height": 1,
            "width": 8,
            "font": ("Roman", 13, "bold"),
            "bg": "#2c409c",
            "fg": "black",
            "activebackground": "#2980b9",
            "highlightbackground": "white",
        }

        self.button1 = tk.Button(self.root, text="Cramer's Rule",
                                 command=lambda: self.run_cramer_code(), **button_design)
        self.button1.pack()

        self.button2 = tk.Button(self.root, text="Permutation and Combination",
                                 command=lambda: self.run_permu_code(), **button_design)
        self.button2.pack()

        self.button3 = tk.Button(self.root, text="Game of Probability",
                                 command=lambda: self.run_coin_code(), **button_design)
        self.button3.pack()

        self.button4 = tk.Button(self.root, text="Linear Function and Discrete Time Signals",
                                 command=lambda: self.run_linear_code(), **button_design)
        self.button4.pack()

        self.exit_button = tk.Button(self.root, text="Exit",
                                     command=lambda: self.root.quit(), **button_design2)
        self.exit_button.pack(ipadx=5, ipady=5, expand=True)

        self.back_button = tk.Button(self.root, text="Back",
                                     command=lambda: self.back(), **button_design3)

        self.button1.place(relx=0.5, rely=0.55, anchor="center")
        self.button2.place(relx=0.5, rely=0.65, anchor="center")
        self.button3.place(relx=0.5, rely=0.75, anchor="center")
        self.button4.place(relx=0.5, rely=0.85, anchor="center")
        self.exit_button.place(relx=0.5, rely=0.95, anchor="center")

    def menu(self):
        # Start by playing the video
        self.play_video("Dragon_resized.mp4")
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

    def run_linear_code(self):
        if self.linear_app_instance is None:
            self.AllforOne()
            self.linear_app_instance = ln.Yukihira(self.root)
            self.back_button.place(relx=0.93, rely=0.93, anchor="center")
            self.play_music_Linear()
        else:
            self.linear_app_instance.master.lift()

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

