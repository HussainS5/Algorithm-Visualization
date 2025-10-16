import random
import os

os.makedirs('RandomFiles', exist_ok=True)

def generate_points_file(filename, num_points=50):
    with open(filename, 'w') as f:
        for _ in range(num_points):
            x = random.randint(-100, 100)
            y = random.randint(-100, 100)
            f.write(f"{x},{y}\n")

# Generate large random integers within a specified 
def generate_integers_file(filename, num_points=2, lower_bound=10000, upper_bound=10**9):
    with open(filename, 'w') as f:
        for _ in range(num_points):
            num = random.randint(lower_bound, upper_bound)
            f.write(f"{num}\n")

# Generate 10 files for each problem
for i in range(10):
    generate_points_file(rf'RandomFiles\points_{i+1}.txt', num_points=50)
    generate_integers_file(rf'RandomFiles\integers_{i+1}.txt', num_points=2)
