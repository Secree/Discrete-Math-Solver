import tkinter as tk
import random

class CoinTossGame:

    def __init__(self, master):
        self.master = master
        self.master.geometry('1500x800')
        self.master.configure(bg='#2c409c')
        self.results = ""
        self.guesses = ""

        self.label = tk.Label(master, text="Welcome to the Coin Game",
                              font=("System", 30),
                              bg='#2c409c')
        self.label.place(relx=2,rely=1)

        self.label2 = tk.Label(master, text="How many times do you want to toss the coin?",
                               font=("System", 30),
                               bg='#2c409c')
        self.label2.pack(padx=25, pady=25)

        self.entry = tk.Entry(master, width=5, font=("System", 32), justify="center")
        self.entry.pack(padx=30, pady=30)

        self.all_results_label = tk.Label(master, font=("Terminal", 18), bg='#2c409c')
        self.all_results_label.pack()
        self.all_results_label.place(relx=0.75,rely=0.16)

        self.your_results_label = tk.Label(master, font=("Terminal", 18), bg='#2c409c')
        self.your_results_label.pack()
        self.your_results_label.place(relx=0.10, rely=0.16)

        button_design = {
            "height": 2,
            "width": 12,
            "font": ("System", 17),
            "bg": "#2c409c",
            "fg": "black",
            "activebackground": "#2980b9",
            "highlightbackground": "white",
        }


        self.start_button = tk.Button(master, text="Start Tossing",
                                      command=self.start_tossing,
                                      **button_design)
        self.start_button.pack()

        self.heads_button = tk.Button(master, text="Heads",
                                      command=lambda: self.check_guess("Heads"),
                                      **button_design)

        self.tails_button = tk.Button(master, text="Tails",
                                      command=lambda: self.check_guess("Tails"),
                                      **button_design)

        self.restart_button = tk.Button(master, text="Restart",
                                        command=self.restart_game,
                                        **button_design)

        self.result_label = tk.Label(master, text="",
                                     font=("Terminal", 18),
                                     bg='#2c409c')
        self.result_label.pack(padx=30, pady=30)

        self.correct_count = 0
        self.wrong_guess = 0
        self.total_tosses = 0
        self.total_tosses2 = self.total_tosses
        self.round_number = 0

    def start_tossing(self):
        try:
            toss_count = int(self.entry.get())
            self.total_tosses = toss_count
            self.heads_button.pack()
            self.tails_button.pack()
            self.start_button.pack_forget()
            self.restart_button.pack_forget()  # Hide the restart button

        except ValueError:
            self.result_label.config(text="Please enter a valid number.")

    def check_guess(self, guess):
        toss_result = random.choice(["Heads", "Tails"])

        self.results += f"Round {self.round_number+1}: {toss_result}\n"
        self.all_results_label.configure(text="Results: \n\n" + self.results + "\n")

        self.guesses += f"Round {self.round_number + 1}: {guess}\n"
        self.your_results_label.configure(text="Guess: \n\n" + self.guesses + "\n")

        if guess == toss_result:
            self.correct_count += 1
            self.round_number += 1
        else:
            self.wrong_guess += 1
            self.round_number += 1

        self.total_tosses -= 1
        self.total_tosses2 += 1

        if self.total_tosses == 0:
            self.end_game()
        else:
            self.result_label.config(text=f"Round {self.round_number}\n\n Result: {toss_result}")

    def winrate(self):
        total = (self.correct_count / self.total_tosses2) * 100
        return round(total, 3)

    def end_game(self):
        self.start_button.pack_forget()
        self.heads_button.pack_forget()
        self.tails_button.pack_forget()
        self.restart_button.pack()  # Show the restart button
        self.result_label.config(text=f"Game Over!\nCorrect Guesses: {self.correct_count}\n"
                                      f"Wrong Guesses: {self.wrong_guess}\n"
                                      f"Winrate: {self.winrate()}%")

    def restart_game(self):
        self.correct_count = 0
        self.wrong_guess = 0
        self.total_tosses = 0
        self.total_tosses2 = 0
        self.round_number = 0
        self.results = ""  # Reset results to an empty string
        self.all_results_label.configure(text="")
        self.result_label.config(text="")
        self.guesses = ""  # Reset results to an empty string
        self.your_results_label.configure(text="")
        self.result_label.config(text="")
        self.entry.delete(0, tk.END)
        self.restart_button.pack_forget()
        self.start_button.pack()

    @staticmethod
    def run():
        if __name__ == "__main__":
            root = tk.Tk()
            app = CoinTossGame(root)
            root.mainloop()

    def destroy_all(self):
        self.label.destroy()
        self.label2.destroy()
        self.entry.destroy()
        self.start_button.destroy()
        self.heads_button.destroy()
        self.tails_button.destroy()
        self.restart_button.destroy()
        self.result_label.destroy()

CoinTossGame.run()
