import sys

def check_indentation(filename):
    """Проверить отступы в файле."""
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    for i, line in enumerate(lines, 1):
        if '\t' in line:
            print(f"Строка {i}: НАЙДЕН ТАБ")
            print(f"  {repr(line[:50])}")
        # Проверяем отступы после def/class
        if line.strip().startswith(('def ', 'class ')):
            # Следующая строка должна иметь +4 пробела
            if i < len(lines) and lines[i].strip():
                expected = len(line) - len(line.lstrip()) + 4
                actual = len(lines[i]) - len(lines[i].lstrip())
                if expected != actual:
                    print(f"Строка {i+1}: Неправильный отступ. Ожидалось: {expected}, Фактически: {actual}")

if __name__ == "__main__":
    check_indentation("config.py")  # замените на имя вашего файла