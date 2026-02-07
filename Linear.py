import matplotlib.pyplot as plt
import numpy as np
from tkinter import Tk, Entry, Scale, Frame, Checkbutton, IntVar
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class Yukihira:
    def __init__(self, master):
        self.master = master
        self.master.title("Multiple Sine Wave Plotter")
        self.master.geometry("1500x800")
        self.master.configure(bg='#2c409c')

        self.fig, self.ax = plt.subplots(figsize=(6, 4))
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.master)
        self.canvas_widget = self.canvas.get_tk_widget()
        self.canvas_widget.pack()
        self.canvas_widget.place(relx=0.30,rely=0.06)

        self.num_graphs_entry = Entry(self.master, width=5,font=("System",32),justify="center")
        self.num_graphs_entry.insert(0, "1")
        self.num_graphs_entry.bind("<Return>", self.on_num_graphs_entry_change)
        self.num_graphs_entry.pack()
        self.num_graphs_entry.place(relx=0.15,rely=0.258)

        self.is_continuous = IntVar()
        self.check_continuous = Checkbutton(self.master, text="Continuous", variable=self.is_continuous, command=self.update, font=("System",32))
        self.check_continuous.pack()
        self.check_continuous.place(relx=0.75,rely=0.25)

        self.frame_above = Frame(self.master)
        self.frame_above.pack(side="bottom",pady=188)




        self.num_graphs = int(self.num_graphs_entry.get())
        self.amplitude_scales = []
        self.frequency_scales = []
        self.create_scales(self.num_graphs)
        self.update(0)

    def update(self, frame):
        self.ax.clear()

        for i in range(min(self.num_graphs, 10)):
            amplitude = self.amplitude_scales[i].get()
            frequency = self.frequency_scales[i].get()

            x_continuous = np.linspace(-5 * np.pi, 5 * np.pi, 1000)
            x_discrete = np.arange(-5 * np.pi, 5 * np.pi, 0.05 * np.pi)
            y_continuous = amplitude * np.sin(frequency / 5 * x_continuous * np.pi / 2)
            y_discrete = amplitude * np.sin(frequency / 5 * x_discrete * np.pi / 2)

            if self.is_continuous.get():
                self.ax.plot(x_continuous, y_continuous, label=f"Graph {i + 1} (Continuous)")
            else:
                colors = ['b', 'g', 'r', 'c', 'm', 'y', 'k', 'p', 'o', 'v']
                self.ax.stem(x_discrete, y_discrete, linefmt=f'{colors[i]}-', markerfmt=' ', basefmt=' ',
                             label=f"Graph {i + 1} (Discrete)")

        self.ax.legend(loc='upper right', title='Graphs', bbox_to_anchor=(0.98, 1), ncol=2)
        self.ax.set_xlim(-10, 10)
        self.ax.set_ylim(-10, 10)
        self.canvas.draw()

    def on_num_graphs_entry_change(self, event):
        self.num_graphs = int(self.num_graphs_entry.get())
        self.create_scales(self.num_graphs)
        self.update(0)

    def create_scales(self, num_graphs):
        for scale in self.amplitude_scales + self.frequency_scales:
            scale.destroy()

        self.amplitude_scales = [Scale(self.frame_above, from_=1, to=10, orient="horizontal",
                                       label=f"Amplitude {i + 1}", length=100, command=lambda val, i=i: self.update(0))
                                 for i in range(min(10, num_graphs))]

        self.frequency_scales = [Scale(self.frame_above, from_=1, to=10, orient="horizontal",
                                       label=f"Frequency {i + 1}", length=100, command=lambda val, i=i: self.update(0))
                                 for i in range(min(10, num_graphs))]

        for i in range(0, min(10, num_graphs)):
            self.amplitude_scales[i].grid(row=0, column=i, padx=10)
            self.frequency_scales[i].grid(row=1, column=i, padx=10)

        amplitude_scales_6_to_10 = [Scale(self.frame_below, from_=1, to=10, orient="horizontal",
                                          label=f"Amplitude {i + 1}", length=100, command=lambda val, i=i: self.update(0))
                                     for i in range(10, min(10, num_graphs))]

        frequency_scales_6_to_10 = [Scale(self.frame_below, from_=1, to=10, orient="horizontal",
                                          label=f"Frequency {i + 1}", length=100, command=lambda val, i=i: self.update(0))
                                     for i in range(10, min(10, num_graphs))]

        for i in range(0, min(10, num_graphs - 10)):
            amplitude_scales_6_to_10[i].grid(row=0, column=i, padx=10)
            frequency_scales_6_to_10[i].grid(row=1, column=i, padx=10)

        self.update(0)

    def run(self):
        if __name__ == "__main__":
            root = Tk()
            app = Yukihira(root)
            root.mainloop()

    def destroy_all(self):
        for scale in self.amplitude_scales + self.frequency_scales:
            scale.destroy()

        self.num_graphs_entry.destroy()
        self.check_continuous.destroy()
        self.frame_above.destroy()
        self.canvas_widget.destroy()