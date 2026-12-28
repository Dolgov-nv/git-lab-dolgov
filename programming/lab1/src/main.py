import random

def generate_matrix(rows, cols):
    """Генерирует матрицу размером rows x cols из случайных чисел."""
    return [[random.randint(1, 10) for _ in range(cols)] for _ in range(rows)]

def save_matrix(matrix, filename='matrix.txt'):
    """Сохраняет матрицу построчно в текстовый файл."""
    with open(filename, 'w', encoding='utf-8') as f:
        for row in matrix:
            f.write(' '.join(map(str, row)) + '
')

def multiply_elements(matrix):
    """Вычисляет произведение всех элементов матрицы."""
    result = 1
    for row in matrix:
        for val in row:
            result *= val
    return result

if __name__ == '__main__':
    matrix = generate_matrix(3, 4)
    print('Сгенерированная матрица:')
    for row in matrix:
        print(row)
    save_matrix(matrix)
    print('Произведение элементов:', multiply_elements(matrix))
