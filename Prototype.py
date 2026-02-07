import tkinter as tk
from PIL import Image, ImageTk


class MHA:
    def __init__(self):
        self.root = tk.Tk()
        self.root.geometry("1000x600")
        self.root.resizable(False, False)
        self.root.title('JJ')
        self.is_running = False



    def menu(self, text_color="black"):
        # Open image file
        image = Image.open("Black (1).jpg")
        self.bg = ImageTk.PhotoImage(image)

        # Create Canvas
        self.canvas1 = tk.Canvas(self.root, width=400, height=400, bg="white")
        self.canvas1.pack(fill="both", expand=True)

        # Display image
        self.canvas1.create_image(0, 0, image=self.bg, anchor="nw")

        # Create and display text labels
        welcome_text = "Welcome to our GUI, J&J"
        additional_text = "Choose what you want:"

        self.canvas1.create_text(500, 50, text=welcome_text,
                                 font=('Courier', 30), fill=text_color,
                                 anchor="center", justify="center", width=400)

        self.canvas1.create_text(500, 250, text=additional_text,
                                 font=('Courier', 20, 'bold'), fill=text_color,
                                 anchor="center", justify="center", width=400)

        button_design = {
            "height": 2,
            "width": 40,
            "font": ("Playfair", 13),
            "bg": "#2c409c",  # Background color
            "fg": "black",  # Foreground (text) color
            "activebackground": "#2980b9",  # Background color when the button is clicked
            "highlightbackground": "white",  # Background color when focused
        }

        button_design2 = {
            "height": 1,
            "width": 7,
            "font": ("Courier", 13),
            "bg": "#2c409c",  # Background color
            "fg": "black",  # Foreground (text) color
            "activebackground": "#2980b9",  # Background color when the button is clicked
            "highlightbackground": "white",  # Background color when focused
        }

        button_design3 = {
            "height": 1,
            "width": 8,
            "bg": "#2c409c",  # Background color
            "fg": "black",  # Foreground (text) color
            "activebackground": "#2980b9",  # Background color when the button is clicked
            "highlightbackground": "white",  # Background color when focused
        }

        self.button1 = tk.Button(self.root, text="Cramer's Rule",
                                 command=self.perform_action1, **button_design)

        self.button2 = tk.Button(self.root, text="Permutation and Combination",
                                 command=self.perform_action2, **button_design)

        self.button3 = tk.Button(self.root, text="Game of Probability",
                                 command=self.perform_action3, **button_design)

        self.button4 = tk.Button(self.root, text="Linear Function and Discrete Time Signals",
                                 command=self.perform_action4, **button_design)

        self.exit_button = tk.Button(self.root, text="Exit",
                                     command=self.root.destroy, **button_design2)

        self.back_button = tk.Button(self.root, text="Back",
                                     command=self.back, **button_design3)

        # Place Buttons with a simple vertical distance
        self.button1.place(relx=0.5, rely=0.55, anchor="center")
        self.button2.place(relx=0.5, rely=0.65, anchor="center")
        self.button3.place(relx=0.5, rely=0.75, anchor="center")
        self.button4.place(relx=0.5, rely=0.85, anchor="center")
        self.exit_button.place(relx=0.5, rely=0.95, anchor="center")
        self.back_button.place(relx=0.93, rely=0.93, anchor="center")

        # Execute tkinter
        self.start_mainloop()

    def start_mainloop(self):
        if not self.is_running:
            self.is_running = True
            self.root.after(100, self.check_mainloop)  # Check the mainloop status periodically
            self.root.mainloop()

    def check_mainloop(self):
        if self.is_running:
            # Do something while mainloop is running
            self.root.after(100, self.check_mainloop)  # Check again after 100 milliseconds

    def perform_action1(self):
        # Placeholder for the action when any of the main buttons is clicked
        pass

    def perform_action2(self):
        # Placeholder for the action when any of the main buttons is clicked
        pass
    def perform_action3(self):
        self.canvas1.delete("all")
        self.button1.destroy()
        self.button2.destroy()
        self.button3.destroy()
        self.button4.destroy()
        self.exit_button.destroy()
        pass

    def perform_action4(self):
        # Placeholder for the action when any of the main buttons is clicked
        pass

    def back(self):
        self.button1.destroy()
        self.button2.destroy()
        self.button3.destroy()
        self.button4.destroy()
        self.menu()


mina = MHA()
mina.menu(text_color="White")  # You can change the color here (e.g., "red", "green", etc.)
