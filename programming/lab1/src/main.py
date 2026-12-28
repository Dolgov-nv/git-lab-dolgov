import random

def generate_matrix(rows, cols):
    return [[random.randint(1, 10) for _ in range(cols)] for _ in range(rows)]

if __name__ == '__main__':
    matrix = generate_matrix(3, 4)
    for row in matrix:
        print(row)
