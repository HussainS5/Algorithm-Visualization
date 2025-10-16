import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.animation import FuncAnimation
import tkinter as tk
from tkinter import filedialog, messagebox
import subprocess

# Recursive Karatsuba multiplication with animation
# Recursive Karatsuba multiplication with unique node identifiers
def karatsuba(x, y, graph, parent=None, frames=None, level=0):
    # Base case for single-digit multiplication
    if x < 10 or y < 10:
        result = x * y
        node_id = (x, y, level)  # Add level to make the node unique
        graph.add_node(node_id, label=f"k({x}, {y})\n{result}")
        if parent:
            graph.add_edge(parent, node_id)
        if frames is not None:
            frames.append(graph.copy())  # Save frame
        return result

    # Calculate the size of the numbers
    n = max(len(str(x)), len(str(y)))
    m = n // 2

    # Split the numbers into halves
    high1, low1 = divmod(x, 10**m)
    high2, low2 = divmod(y, 10**m)

    # Perform recursive multiplications
    z0 = karatsuba(low1, low2, graph, (x, y, level), frames, level + 1)
    z1 = karatsuba((low1 + high1), (low2 + high2), graph, (x, y, level), frames, level + 1)
    z2 = karatsuba(high1, high2, graph, (x, y, level), frames, level + 1)

    # Combine results using Karatsuba formula
    result = (z2 * 10**(2*m)) + ((z1 - z2 - z0) * 10**m) + z0
    node_id = (x, y, level)  # Add level to make the node unique
    graph.add_node(node_id, label=f"k({x}, {y})\n{result}")
    if parent:
        graph.add_edge(parent, node_id)
    if frames is not None:
        frames.append(graph.copy())  # Save frame

    return result

# Function to update frames for animation
def update(frame, pos, graph, ax):
    ax.clear()
    labels = nx.get_node_attributes(frame, 'label')
    nx.draw(
        frame,
        pos,
        with_labels=True,
        labels=labels,
        node_size=3000,
        node_color="lightblue",
        font_size=10,
        ax=ax,
    )
    ax.set_title("Karatsuba Multiplication Animation", fontsize=14)

# Visualize the Karatsuba tree as animation
def animate_karatsuba(x, y):
    graph = nx.DiGraph()
    frames = []
    result = karatsuba(x, y, graph, frames=frames)

    # Create layout only once to stabilize node positions
    pos = nx.nx_pydot.pydot_layout(graph, prog="dot")

    # Setup the animation
    fig, ax = plt.subplots(figsize=(10, 8))

    def update_with_labels(frame):
        ax.clear()
        labels = nx.get_node_attributes(frame, 'label')
        nx.draw(
            frame,
            pos,
            with_labels=True,
            labels=labels,
            node_size=3000,
            node_color="lightblue",
            font_size=10,
            ax=ax,
        )
        # Title at the top with values of x and y
        ax.text(0.5, 1.05, f"Karatsuba Multiplication Animation\nx = {x}, y = {y}",
                transform=ax.transAxes, fontsize=14, ha="center")

        # Final result at the bottom if it's the last frame
        if frame == frames[-1]:
            ax.text(0.5, -0.1, f"Final Result: {result}",
                    transform=ax.transAxes, fontsize=14, ha="center", color="darkgreen")

        ax.set_title("", fontsize=14)  # Avoid title overriding the text

    ani = FuncAnimation(
        fig,
        update_with_labels,
        frames=frames,
        interval=1000,  # 1 second per step
        repeat=False,
    )

    # Show the animation
    plt.show()

    print(f"Final Result: {result}")

def select_file():
    file_path = filedialog.askopenfilename()
    if "integers" in file_path:
        with open(file_path, 'r') as f:
            lines = f.readlines()
            x = int(lines[0].strip())  # First integer
            y = int(lines[1].strip())  # Second integer

        animate_karatsuba(x, y)
    else:
        messagebox.showerror("Error", "Invalid file selected.")

def generate_random_files():
    try:
        subprocess.run(['python', 'RandomFile.py'], check=True)
        messagebox.showinfo("Success", "Random files generated successfully!")
    except subprocess.CalledProcessError as e:
        messagebox.showerror("Error", f"Failed to generate files.\nError: {e}")
    except FileNotFoundError:
        messagebox.showerror("Error", "RandomFile.py not found. Please ensure the script is in the same directory.")


# Set up the main window
root = tk.Tk()
root.geometry("1920x1080")
root.minsize(300, 100)
root.title("TEAM DISCIMUS")

# Add GUI components

label = tk.Label(root, text="INTEGER MULTIPLICATION Algorithm Visualizer", font=("Helvetica", 16, "bold"))
label.pack(pady=20)

btn_generate_files = tk.Button(root, text="Generate Random Files", command=generate_random_files)
btn_generate_files.pack(pady=10)


btn_select_file = tk.Button(root, text="Select File", command=lambda: select_file())
btn_select_file.pack(pady=10)

root.mainloop()