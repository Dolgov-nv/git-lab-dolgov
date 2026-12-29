def analyze_text(text):
    """Возвращает кортеж из количества строк и слов в тексте."""
    lines = text.splitlines()
    words = text.split()
    return len(lines), len(words)

def char_frequency(text):
    """Подсчитывает частоту встречаемости букв без учета регистра."""
    freq = {}
    for ch in text.lower():
        if ch.isalpha():
            freq[ch] = freq.get(ch, 0) + 1
    return freq

if __name__ == '__main__':
    sample = 'Привет мир
Изучаем Git и Python'
    print('Строк и слов:', analyze_text(sample))
    print('Частота букв:', char_frequency(sample))
