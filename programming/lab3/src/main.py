def analyze_text(text):
    lines = text.splitlines()
    words = text.split()
    return len(lines), len(words)

if __name__ == '__main__':
    sample = 'Привет мир
Изучаем Git и Python'
    print(analyze_text(sample))
