import tkinter as tk
from itertools import permutations, combinations

class PermutationCombinationApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1500x800")
        self.root.configure(bg='#2c409c')



        label = {
            "font": ("System", 40),
            "bg": "#2c409c"
        }

        button1 = {
            "font": ("System", 40),
            "bg": "#2c409c"
        }



        # Entry widgets
        self.label_n = tk.Label(root, text="Enter n:", **label)

        self.entry_n = tk.Entry(root)

        self.label_r = tk.Label(root, text="Enter r:", **label)

        self.entry_r = tk.Entry(root)

        # Buttons
        self.permutation_button = tk.Button(root, text="Permutation",
                                            command=self.calculate_permutation,
                                            **button1
                                            )
        self.combination_button = tk.Button(root, text="Combination",
                                            command=self.calculate_combination,
                                            **button1
                                            )

        # Results display
        self.result_label = tk.Label(root, text="Results:",
                                     font=("System", 20),
                                     bg='#2c409c'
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


