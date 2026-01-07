class Stack:
    def __init__(self):
        """Инициализация пустого стека"""
        self.items = []
    
    def is_empty(self):
        """Проверка стека на пустоту"""
        return len(self.items) == 0
    
    def push(self, item):
        """Добавление нового элемента на вершину стека"""
        self.items.append(item)
    
    def pop(self):
        """Удаление и возврат верхнего элемента стека"""
        if self.is_empty():
            raise IndexError("Невозможно извлечь элемент из пустого стека")
        return self.items.pop()
    
    def peek(self):
        """Возврат верхнего элемента стека без его удаления"""
        if self.is_empty():
            raise IndexError("Невозможно получить элемент из пустого стека")
        return self.items[-1]
    
    def size(self):
        """Возврат количества элементов в стеке"""
        return len(self.items)


def is_balanced(brackets_string):
    """
    Проверяет сбалансированность скобок в строке
    
    Args:
        brackets_string (str): Строка со скобками для проверки
        
    Returns:
        str: "Сбалансированно" или "Несбалансированно"
    """
    # Создаем экземпляр стека
    stack = Stack()
    
    # Словарь соответствия открывающих и закрывающих скобок
    bracket_pairs = {
        '(': ')',
        '[': ']',
        '{': '}'
    }
    
    # Проходим по каждому символу в строке
    for char in brackets_string:
        # Если символ - открывающая скобка, кладем ее в стек
        if char in bracket_pairs.keys():
            stack.push(char)
        # Если символ - закрывающая скобка
        elif char in bracket_pairs.values():
            # Если стек пуст - несбалансированно
            if stack.is_empty():
                return "Несбалансированно"
            
            # Извлекаем последнюю открывающую скобку из стека
            last_opening = stack.pop()
            
            # Проверяем, соответствует ли закрывающая скобка последней открывающей
            if bracket_pairs[last_opening] != char:
                return "Несбалансированно"
    
    # Если после обработки всех символов стек пуст - сбалансированно
    # Иначе - несбалансированно (не все скобки закрыты)
    return "Сбалансированно" if stack.is_empty() else "Несбалансированно"


# Альтернативная реализация той же функции (более краткая)
def is_balanced_alt(brackets_string):
    """Альтернативная реализация проверки сбалансированности скобок"""
    stack = Stack()
    pairs = {'(': ')', '[': ']', '{': '}'}
    
    for char in brackets_string:
        if char in pairs:
            stack.push(char)
        elif char in pairs.values():
            if stack.is_empty() or pairs[stack.pop()] != char:
                return "Несбалансированно"
    
    return "Сбалансированно" if stack.is_empty() else "Несбалансированно"


# Тестирование функции
if __name__ == "__main__":
    # Тестовые примеры из условия
    test_cases = [
        ("(((([{}]))))", "Сбалансированно"),
        ("[([])((([[[]]])))]{()}", "Сбалансированно"),
        ("{{[()]}}", "Сбалансированно"),
        ("}{}", "Несбалансированно"),
        ("{{[(])]}}", "Несбалансированно"),
        ("[[{())}]", "Несбалансированно"),
        ("", "Сбалансированно"),  # Пустая строка считается сбалансированной
        ("()", "Сбалансированно"),
        ("())", "Несбалансированно"),
        ("([{}])", "Сбалансированно"),
        ("([{]})", "Несбалансированно"),
    ]
    
    print("Тестирование проверки сбалансированности скобок:")
    print("-" * 50)
    
    for test_string, expected in test_cases:
        result = is_balanced(test_string)
        status = "✓" if result == expected else "✗"
        print(f"{status} '{test_string}' -> {result} (ожидалось: {expected})")
    
    print("\n" + "=" * 50)
    
    # Интерактивный режим
    while True:
        user_input = input("\nВведите строку со скобками для проверки (или 'выход' для завершения): ")
        
        if user_input.lower() in ['выход', 'exit', 'quit', 'q']:
            print("Программа завершена.")
            break
        
        if user_input.strip() == "":
            print("Вы ввели пустую строку.")
            continue
        
        result = is_balanced(user_input)
        print(f"Результат: {result}")      