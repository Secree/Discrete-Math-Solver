import tkinter as tk
from itertools import permutations, combinations

class PermutationCombinationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Permutation and Combination Calculator")
        self.root.geometry("1000x600")
        self.root.resizable(True, True)
        self.root.configure(bg='#ADD8E6')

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
        self.result_text = tk.Text(root, height=10, width=50, wrap="word", font=("Courier", 15))

        # Grid layout
        self.label_n.grid(row=0, column=0, pady=10, sticky=tk.E)
        self.entry_n.grid(row=0, column=1, pady=10, sticky=tk.W)
        self.label_r.grid(row=1, column=0, pady=10, sticky=tk.E)
        self.entry_r.grid(row=1, column=1, pady=10, sticky=tk.W)
        self.permutation_button.grid(row=2, column=0, columnspan=2, pady=10)
        self.combination_button.grid(row=3, column=0, columnspan=2, pady=10)
        self.result_label.grid(row=4, column=0, columnspan=2, pady=10)
        self.result_text.grid(row=5, column=0, columnspan=2, pady=10)

        # Configure row and column weights
        for i in range(6):  # Number of rows
            self.root.grid_rowconfigure(i, weight=1)

        for i in range(2):  # Number of columns
            self.root.grid_columnconfigure(i, weight=1)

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

        # Center the text
        self.result_text.tag_configure("center", justify='center')
        self.result_text.tag_add("center", 1.0, "end")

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

if __name__ == "__main__":
    root = tk.Tk()
    app = PermutationCombinationApp(root)
    root.mainloop()
