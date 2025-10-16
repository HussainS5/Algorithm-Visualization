import matplotlib.pyplot as plt
import math
import random
from time import sleep
import tkinter as tk
from tkinter import filedialog, messagebox
import subprocess

# Helper function to calculate distance between two points
def distance(point1, point2):
    return math.sqrt((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2)

# Brute force method for closest pair of points (for small subsets)
def brute_force(points, ax, min_line):
    min_dist = float('inf')
    closest_pair = (None, None)
    n = len(points)
    for i in range(n):
        for j in range(i + 1, n):
            dist = distance(points[i], points[j])
            
            # Highlight the points being compared
            line, = ax.plot(
                [points[i][0], points[j][0]],
                [points[i][1], points[j][1]],
                'r--',
                alpha=0.5
            )
            text = ax.annotate(
                f'{dist:.2f}',
                ((points[i][0] + points[j][0]) / 2, (points[i][1] + points[j][1]) / 2),
                fontsize=8,
                color='blue'
            )
            plt.pause(0.15)  # Longer delay between calculations
            
            if dist < min_dist:
                # Update minimum distance line
                if min_line[0]:
                    min_line[0].remove()
                min_line[0], = ax.plot(
                    [points[i][0], points[j][0]],
                    [points[i][1], points[j][1]],
                    'g-',
                    linewidth=2
                )
                closest_pair = (points[i], points[j])
                min_dist = dist
            else:
                text.remove()  # Remove the distance value if it's not the minimum
            
            line.remove()  # Remove temporary comparison line
    return closest_pair, min_dist

# Divide and conquer method
def closest_pair(points, ax, min_line):
    if len(points) <= 3:
        return brute_force(points, ax, min_line)
    
    # Sort points by x-coordinate
    points.sort(key=lambda point: point[0])
    mid = len(points) // 2
    left_points = points[:mid]
    right_points = points[mid:]
    mid_x = points[mid][0]
    
    # Draw the dividing line
    dividing_line = ax.axvline(mid_x, color='blue', linestyle='--')
    plt.pause(0.15)

    # Recursive calls for left and right halves
    left_pair, left_min_dist = closest_pair(left_points, ax, min_line)
    right_pair, right_min_dist = closest_pair(right_points, ax, min_line)
    
    # Remove dividing line when done
    dividing_line.remove()
    
    # Minimum distance between left and right halves
    min_dist = min(left_min_dist, right_min_dist)
    closest_pair_result = left_pair if left_min_dist < right_min_dist else right_pair

    # Check the middle strip for closer pairs
    strip = [p for p in points if abs(p[0] - mid_x) < min_dist]
    strip.sort(key=lambda point: point[1])  # Sort by y-coordinate
    
    for i in range(len(strip)):
        for j in range(i + 1, min(i + 7, len(strip))):
            dist = distance(strip[i], strip[j])
            line, = ax.plot(
                [strip[i][0], strip[j][0]],
                [strip[i][1], strip[j][1]],
                'r--',
                alpha=0.5
            )
            text = ax.annotate(
                f'{dist:.2f}',
                ((strip[i][0] + strip[j][0]) / 2, (strip[i][1] + strip[j][1]) / 2),
                fontsize=8,
                color='blue'
            )
            plt.pause(0.15)  # Longer delay between calculations
            
            if dist < min_dist:
                # Update minimum distance line
                if min_line[0]:
                    min_line[0].remove()
                min_line[0], = ax.plot(
                    [strip[i][0], strip[j][0]],
                    [strip[i][1], strip[j][1]],
                    'g-',
                    linewidth=2
                )
                closest_pair_result = (strip[i], strip[j])
                min_dist = dist
            else:
                text.remove()  # Remove the distance value if it's not the minimum
            
            line.remove()  # Remove temporary comparison line
    
    return closest_pair_result, min_dist

# Function to visualize the closest pair algorithm
def visualize_closest_pair(points):
    fig, ax = plt.subplots()
    ax.set_title("Closest Pair Visualization")
    ax.set_xlabel("X-axis")
    ax.set_ylabel("Y-axis")
    ax.scatter(*zip(*points), color='black')
    min_line = [None]  # To store the line representing the minimum distance
    closest_pair_result, min_dist = closest_pair(points, ax, min_line)
    
    # Highlight the closest pair
    ax.scatter(
        [closest_pair_result[0][0], closest_pair_result[1][0]],
        [closest_pair_result[0][1], closest_pair_result[1][1]],
        color='red'
    )
    
    # Annotate the minimum distance on the plot
    # plt.annotate(
    #     f"Minimum Distance: {min_dist:.2f}",
    #     ((closest_pair_result[0][0] + closest_pair_result[1][0]) / 2, 
    #      (closest_pair_result[0][1] + closest_pair_result[1][1]) / 2),
    #     fontsize=10,
    #     color='green'
    # )
    
    # Display the minimum distance below the x-axis
    x_min, x_max = ax.get_xlim()
    y_min, y_max = ax.get_ylim()
    ax.text(
        (x_min + x_max) / 2,  # Centered horizontally
        y_min - (y_max - y_min) * 0.1,  # Positioned below the x-axis
        f"Minimum Distance: {min_dist:.2f}",
        fontsize=12,
        color='blue',
        ha='center'  # Horizontal alignment
    )
    
    plt.show()

def select_file():
    file_path = filedialog.askopenfilename()
    if "points" in file_path:
        with open(file_path, 'r') as f:
            points = [tuple(map(int, line.strip().split(','))) for line in f]
        visualize_closest_pair(points)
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


#----------------------------------MAIN FUNTION------------------------------    
# Set up the main window
root = tk.Tk()
root.geometry("1920x1080")
root.minsize(300, 100)
root.title("TEAM DISCIMUS")

# Add GUI components

label = tk.Label(root, text="Closest Point Pair Algorithm Visualizer", font=("Helvetica", 16, "bold"))
label.pack(pady=20)

btn_generate_files = tk.Button(root, text="Generate Random Files", command=generate_random_files)
btn_generate_files.pack(pady=10)

btn_select_file = tk.Button(root, text="Select File", command=lambda: select_file())
btn_select_file.pack(pady=10)

root.mainloop()
