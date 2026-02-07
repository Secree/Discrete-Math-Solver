import matplotlib.pyplot as plt
import numpy as np
from tkinter import Tk, Entry, Scale, Frame, Checkbutton, IntVar
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def update(frame):
    ax.clear()

    for i in range(min(num_graphs, 10)):
        amplitude = amplitude_scales[i].get()
        frequency = frequency_scales[i].get()

        x_continuous = np.linspace(-5 * np.pi, 5 * np.pi, 1000)
        x_discrete = np.arange(-5 * np.pi, 5 * np.pi, 0.05 * np.pi)  # Adjust the spacing as needed
        y_continuous = amplitude * np.sin(frequency / 5 * x_continuous * np.pi/2)
        y_discrete = amplitude * np.sin(frequency / 5 * x_discrete * np.pi/2)

        if is_continuous.get():
            ax.plot(x_continuous, y_continuous, label=f"Graph {i+1} (Continuous)")
        else:
            colors = ['b', 'g', 'r', 'c', 'm', 'y', 'k', 'p', 'o', 'v']  # You can add more colors as needed
            ax.stem(x_discrete, y_discrete, linefmt=f'{colors[i]}-', markerfmt=' ', basefmt=' ', label=f"Graph {i+1} (Discrete)")

    ax.set_title("Multiple Sine Waves")
    ax.legend()

    # Fix the x and y-axis limits
    ax.set_xlim(-10, 10)
    ax.set_ylim(-10, 10)

    # Redraw the canvas
    canvas.draw()

def on_num_graphs_entry_change(event):
    global num_graphs
    num_graphs = int(num_graphs_entry.get())
    create_scales(num_graphs)
    update(0)

def create_scales(num_graphs):
    global amplitude_scales, frequency_scales

    # Clear existing scales
    for scale in amplitude_scales + frequency_scales:
        scale.destroy()

    # Create new scales for graphs 1 to 5
    amplitude_scales = [Scale(frame_above, from_=1, to=10, orient="horizontal", label=f"Amplitude {i+1}", length=100, command=lambda val, i=i: update(0)) for i in range(min(10, num_graphs))]
    frequency_scales = [Scale(frame_above, from_=1, to=10, orient="horizontal", label=f"Frequency {i+1}", length=100, command=lambda val, i=i: update(0)) for i in range(min(10, num_graphs))]

    # Pack scales for graphs 1 to 5 in two columns
    for i in range(0, min(10, num_graphs)):
        amplitude_scales[i].grid(row=0, column=i, padx=10)
        frequency_scales[i].grid(row=1, column=i, padx=10)

    # Create new scales for graphs 6 to 10
    amplitude_scales_6_to_10 = [Scale(frame_below, from_=1, to=10, orient="horizontal", label=f"Amplitude {i+1}", length=100, command=lambda val, i=i: update(0)) for i in range(10, min(10, num_graphs))]
    frequency_scales_6_to_10 = [Scale(frame_below, from_=1, to=10, orient="horizontal", label=f"Frequency {i+1}", length=100, command=lambda val, i=i: update(0)) for i in range(10, min(10, num_graphs))]

    # Pack scales for graphs 6 to 10 in two columns below scales 1 to 5
    for i in range(0, min(10, num_graphs-10)):
        amplitude_scales_6_to_10[i].grid(row=0, column=i, padx=10)
        frequency_scales_6_to_10[i].grid(row=1, column=i, padx=10)

    # Update initially to ensure all graphs are plotted
    update(0)

# Create the main window
root = Tk()
root.title("Multiple Sine Wave Plotter")

# Set the screen size to 1000x600
root.geometry("1500x800")
root.configure(bg='#2c409c')

# Create a canvas for the plot
fig, ax = plt.subplots(figsize=(6, 4))
canvas = FigureCanvasTkAgg(fig, master=root)
canvas_widget = canvas.get_tk_widget()
canvas_widget.pack()

# Entry for entering the number of graphs
num_graphs_entry = Entry(root, width=5)
num_graphs_entry.insert(0, "1")  # Default value
num_graphs_entry.bind("<Return>", on_num_graphs_entry_change)
num_graphs_entry.pack()

# Check button for choosing continuous or discrete graph
is_continuous = IntVar()
check_continuous = Checkbutton(root, text="Continuous", variable=is_continuous, command=lambda: update(0))
check_continuous.pack()

# Create a frame to hold the amplitude and frequency scales for graphs 1 to 5
frame_above = Frame(root)
frame_above.pack()

# Create a frame to hold the amplitude and frequency scales for graph 6 to 10
frame_below = Frame(root)
frame_below.pack()


# Initial plot
num_graphs = int(num_graphs_entry.get())
amplitude_scales = []
frequency_scales = []
create_scales(num_graphs)
update(0)

# Run the Tkinter event loop

root.mainloop()