import tkinter as tk
from sympy import symbols, Eq, Matrix
from itertools import permutations, combinations
import random
class Cramer_run:
    def __init__(self, master):
        self.master = master
        self.master.title("Cramer Rule")
        self.master.geometry('1000x600')
        self.master.resizable(True, True)
        self.master.configure(bg='#ADD8E6')

        # Create input labels and entry widgets
        self.label_ax = tk.Label(self.master, text="Enter coefficient for x in equation 1:",
                                 font=("Courier", 10),
                                 bg='#ADD8E6')

        self.label_by = tk.Label(self.master, text="Enter coefficient for y in equation 1:",
                                 font=("Courier", 10),
                                 bg='#ADD8E6')

        self.label_cz = tk.Label(self.master, text="Enter coefficient for z in equation 1:",
                                 font=("Courier", 10),
                                 bg='#ADD8E6')

        self.label_dx = tk.Label(self.master, text="Enter coefficient for x in equation 2:",
                                 font=("Courier", 10),
                                 bg='#ADD8E6')

        self.label_ey = tk.Label(self.master, text="Enter coefficient for y in equation 2:",
                                 font=("Courier", 10),
                                 bg='#ADD8E6')

        self.label_fz = tk.Label(self.master, text="Enter coefficient for z in equation 2:",
                                 font=("Courier", 10),
                                 bg='#ADD8E6')

        self.label_gx = tk.Label(self.master, text="Enter coefficient for x in equation 3:",
                                 font=("Courier", 10),
                                 bg='#ADD8E6')

        self.label_hy = tk.Label(self.master, text="Enter coefficient for y in equation 3:",
                                 font=("Courier", 10),
                                 bg='#ADD8E6')

        self.label_iz = tk.Label(self.master, text="Enter coefficient for z in equation 3:",
                                 font=("Courier", 10),
                                 bg='#ADD8E6')

        self.label_j = tk.Label(self.master, text="Enter constant term for equation 1:",
                                font=("Courier", 10),
                                bg='#ADD8E6')

        self.label_k = tk.Label(self.master, text="Enter constant term for equation 2:",
                                font=("Courier", 10),
                                bg='#ADD8E6')

        self.label_l = tk.Label(self.master, text="Enter constant term for equation 3:",
                                font=("Courier", 10),
                                bg='#ADD8E6')

        self.entry_ax = tk.Entry(self.master)
        self.entry_by = tk.Entry(self.master)
        self.entry_cz = tk.Entry(self.master)
        self.entry_dx = tk.Entry(self.master)
        self.entry_ey = tk.Entry(self.master)
        self.entry_fz = tk.Entry(self.master)
        self.entry_gx = tk.Entry(self.master)
        self.entry_hy = tk.Entry(self.master)
        self.entry_iz = tk.Entry(self.master)
        self.entry_j = tk.Entry(self.master)
        self.entry_k = tk.Entry(self.master)
        self.entry_l = tk.Entry(self.master)

        # Create solve button
        self.solve_button = tk.Button(self.master, text="Solve",
                                      command=self.solve_button_clicked,
                                      height=2,
                                      width=15,
                                      bg='#ADD8E6')

        # Create result label
        self.result_label = tk.Label(self.master, text="Result will be displayed here.",
                                     font=("Roboto",15),
                                     bg='#ADD8E6')

        # Place widgets on the grid
        row_index = 0
        for label, entry in zip(
            [self.label_ax, self.label_by, self.label_cz, self.label_dx, self.label_ey, self.label_fz,
             self.label_gx, self.label_hy, self.label_iz, self.label_j, self.label_k, self.label_l],
            [self.entry_ax, self.entry_by, self.entry_cz, self.entry_dx, self.entry_ey, self.entry_fz,
             self.entry_gx, self.entry_hy, self.entry_iz, self.entry_j, self.entry_k, self.entry_l]
        ):
            label.grid(row=row_index, column=1, pady=5, padx=5, sticky=tk.W)
            entry.grid(row=row_index, column=2, pady=5, padx=5)
            row_index += 1

        self.solve_button.grid(row=row_index, column=1, columnspan=2, pady=5)
        row_index += 1
        self.result_label.grid(row=row_index, column=1, columnspan=2, pady=10)

        # Add empty columns on each side and configure them to expand
        self.master.columnconfigure(0, weight=1)
        self.master.columnconfigure(3, weight=1)

        # Add empty rows on the top and bottom and configure them to expand
        self.master.rowconfigure(0, weight=1)
        self.master.rowconfigure(row_index + 1, weight=1)

    def solve_system(self, a, b, c, d, e, f, g, h, i, j, k, l):
        x, y, z = symbols('x y z')
        system_eq1 = Eq(a*x + b*y + c*z, j)
        system_eq2 = Eq(d*x + e*y + f*z, k)
        system_eq3 = Eq(g*x + h*y + i*z, l)

        det_main = Matrix([[a, b, c], [d, e, f], [g, h, i]]).det()
        det_x = Matrix([[j, b, c], [k, e, f], [l, h, i]]).det()
        det_y = Matrix([[a, j, c], [d, k, f], [g, l, i]]).det()
        det_z = Matrix([[a, b, j], [d, e, k], [g, h, l]]).det()

        if det_main != 0:
            x_value = det_x / det_main
            y_value = det_y / det_main
            z_value = det_z / det_main
            return x_value, y_value, z_value
        else:
            return None

    def solve_button_clicked(self):
        a = float(self.entry_ax.get())
        b = float(self.entry_by.get())
        c = float(self.entry_cz.get())
        d = float(self.entry_dx.get())
        e = float(self.entry_ey.get())
        f = float(self.entry_fz.get())
        g = float(self.entry_gx.get())
        h = float(self.entry_hy.get())
        i = float(self.entry_iz.get())
        j = float(self.entry_j.get())
        k = float(self.entry_k.get())
        l = float(self.entry_l.get())

        solution = self.solve_system(a, b, c, d, e, f, g, h, i, j, k, l)

        if solution is not None:
            self.result_label.config(text=f"Solution: x = {solution[0]}, y = {solution[1]}, z = {solution[2]}")
        else:
            self.result_label.config(text="The system is inconsistent or has infinite solutions.")

    def run(self):
        if __name__ == "__main__":
            root = tk.Tk()
            app = Cramer_run(root)
            root.mainloop()

    def destroy_all(self):
        for widget in self.master.winfo_children():
            widget.destroy()


class PermutationCombinationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Permutation and Combination Calculator")
        self.root.geometry("1000x600")

        # Entry widgets
        self.label_n = tk.Label(root, text="Enter n:",
                                font=("Courier", 20),
                                bg='#ADD8E6'
                                )
        self.entry_n = tk.Entry(root)

        self.label_r = tk.Label(root, text="Enter r:",
                                font=("Courier", 20),
                                bg='#ADD8E6'
                                )
        self.entry_r = tk.Entry(root)

        # Buttons
        self.permutation_button = tk.Button(root, text="Permutation",
                                            command=self.calculate_permutation,
                                            font=("Courier", 20),
                                            bg='#ADD8E6'
                                            )
        self.combination_button = tk.Button(root, text="Combination",
                                            command=self.calculate_combination,
                                            font=("Courier", 20),
                                            bg='#ADD8E6'
                                            )

        # Results display
        self.result_label = tk.Label(root, text="Results:",
                                     font=("Courier", 20),
                                     bg='#ADD8E6'
                                     )
        self.result_text = tk.Text(root, height=10, width=50)

        # Pack layout
        self.label_n.pack(pady=10)
        self.entry_n.pack(pady=10)
        self.label_r.pack(pady=10)
        self.entry_r.pack(pady=10)
        self.permutation_button.pack(pady=10)
        self.combination_button.pack(pady=10)
        self.result_label.pack(pady=10)
        self.result_text.pack(pady=10)

    def calculate_permutation(self):
        n = int(self.entry_n.get())
        r = int(self.entry_r.get())
        result = list(permutations(range(1, n + 1), r))
        self.display_result(result)

    def calculate_combination(self):
        n = int(self.entry_n.get())
        r = int(self.entry_r.get())
        result = list(combinations(range(1, n + 1), r))
        self.display_result(result)

    def display_result(self, result):
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, f"Total: {len(result)}\n\n")
        for item in result:
            self.result_text.insert(tk.END, str(item) + "\n")

    def run(self):
        if __name__ == "__main__":
            root = tk.Tk()
            app = PermutationCombinationApp(root)
            root.mainloop()

    def destroy_all(self):
        # Destroy all widgets created by the application
        self.label_n.destroy()
        self.entry_n.destroy()
        self.label_r.destroy()
        self.entry_r.destroy()
        self.permutation_button.destroy()
        self.combination_button.destroy()
        self.result_label.destroy()
        self.result_text.destroy()



class CoinTossGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Coin Toss Game")
        self.master.geometry('1000x600')  # Set the initial size of the window
        self.master.resizable(True, True)  # Allow the window to be resizable in both dimensions
        self.master.configure(bg='#ADD8E6')

        self.label = tk.Label(master, text="How many times do you want to toss the coin?",
                              font=("Courier", 25),
                              bg='#ADD8E6')
        self.label.pack(padx=30,pady=30)

        self.entry = tk.Entry(master)
        self.entry.pack(padx=30, pady=30)

        self.start_button = tk.Button(master, text="Start Tossing",
                                      height=3,
                                      width=25,
                                      font=("Playfair", 13),
                                      bg='#ADD8E6',
                                      command=self.start_tossing)
        self.start_button.pack()

        self.heads_button = tk.Button(master, text="Heads",
                                      height=2,
                                      width=20,
                                      font=("Playfair", 13),
                                      bg='#ADD8E6',
                                      command=lambda: self.check_guess("Heads"))

        self.tails_button = tk.Button(master, text="Tails",
                                      height=2,
                                      width=20,
                                      font=("Playfair", 13),
                                      bg='#ADD8E6',
                                      command=lambda: self.check_guess("Tails"))

        self.result_label = tk.Label(master, text="",
                                     font=("Courier", 25),
                                     bg='#ADD8E6'
                                     )
        self.result_label.pack(padx=30, pady=30)

        self.correct_count = 0
        self.total_tosses = 0

    def start_tossing(self):
        try:
            toss_count = int(self.entry.get())
            self.total_tosses = toss_count

            self.heads_button.pack()
            self.tails_button.pack()
            self.start_button.config(state=tk.DISABLED)
        except ValueError:
            self.result_label.config(text="Please enter a valid number.")

    def check_guess(self, guess):
        toss_result = random.choice(["Heads", "Tails"])

        if guess == toss_result:
            self.correct_count += 1

        self.total_tosses -= 1

        if self.total_tosses == 0:
            self.end_game()
        else:
            self.result_label.config(text=f"Result: {toss_result}")

    def end_game(self):
        self.heads_button.config(state=tk.DISABLED)
        self.tails_button.config(state=tk.DISABLED)
        self.result_label.config(text=f"Game Over!\nCorrect Guesses: {self.correct_count}\nWrong Guesses: {self.total_tosses}")

    def run(self):
        if __name__ == "__main__":
            root = tk.Tk()
            app = CoinTossGame(root)
            root.mainloop()

    def destroy_all(self):
        self.label.destroy()
        self.entry.destroy()
        self.start_button.destroy()
        self.heads_button.destroy()
        self.tails_button.destroy()
        self.result_label.destroy()


CoinTossGame.run()

