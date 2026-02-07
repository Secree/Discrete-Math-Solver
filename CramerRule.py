import tkinter as tk
from sympy import symbols, Eq, Matrix

class Cramer_run:
    def __init__(self, master):
        self.master = master
        self.master.geometry('1500x800')
        self.master.configure(bg='#2c409c')

        # Create input labels and entry widgets
        self.label_ax = tk.Label(self.master, text="Enter coefficient for x in equation 1:",
                                 font=("Terminal", 10),
                                 bg='#2c409c')

        self.label_by = tk.Label(self.master, text="Enter coefficient for y in equation 1:",
                                 font=("Terminal", 10),
                                 bg='#2c409c')

        self.label_cz = tk.Label(self.master, text="Enter coefficient for z in equation 1:",
                                 font=("Terminal", 10),
                                 bg='#2c409c')

        self.label_dx = tk.Label(self.master, text="Enter coefficient for x in equation 2:",
                                 font=("Terminal", 10),
                                 bg='#2c409c')

        self.label_ey = tk.Label(self.master, text="Enter coefficient for y in equation 2:",
                                 font=("Terminal", 10),
                                 bg='#2c409c')

        self.label_fz = tk.Label(self.master, text="Enter coefficient for z in equation 2:",
                                 font=("Terminal", 10),
                                 bg='#2c409c')

        self.label_gx = tk.Label(self.master, text="Enter coefficient for x in equation 3:",
                                 font=("Terminal", 10),
                                 bg='#2c409c')

        self.label_hy = tk.Label(self.master, text="Enter coefficient for y in equation 3:",
                                 font=("Terminal", 10),
                                 bg='#2c409c')

        self.label_iz = tk.Label(self.master, text="Enter coefficient for z in equation 3:",
                                 font=("Terminal", 10),
                                 bg='#2c409c')

        self.label_j = tk.Label(self.master, text="Enter constant term for equation 1:",
                                font=("Terminal", 10),
                                bg='#2c409c')

        self.label_k = tk.Label(self.master, text="Enter constant term for equation 2:",
                                font=("Terminal", 10),
                                bg='#2c409c')

        self.label_l = tk.Label(self.master, text="Enter constant term for equation 3:",
                                font=("Terminal", 10),
                                bg='#2c409c')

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
                                      font=("Terminal", 20),
                                      height=2,
                                      width=13,
                                      bg='#2c409c')

        # Create result label
        self.result_label = tk.Label(self.master, text="Result will be displayed here:",
                                     font=("Terminal",20),
                                     bg='#2c409c')

        # Place widgets on the grid
        row_index = 1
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

if __name__ == "__main__":
    root = tk.Tk()
    app = Cramer_run(root)
    root.mainloop()
