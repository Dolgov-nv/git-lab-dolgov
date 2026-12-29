users = [
    {'name': 'Алексей', 'age': 20, 'city': 'Чебоксары'},
    {'name': 'Мария', 'age': 22, 'city': 'Казань'},
    {'name': 'Иван', 'age': 22, 'city': 'Москва'},
    {'name': 'Елена', 'age': 19, 'city': 'Чебоксары'}
]

def filter_users(data, **kwargs):
    """Фильтрует список словарей по переданным именованным аргументам."""
    return [item for item in data if all(item.get(k) == v for k, v in kwargs.items())]

def print_users(title, user_list):
    """Выводит отформатированный список найденных пользователей."""
    print(f'=== {title} ===')
    if not user_list:
        print('Совпадений не найдено.')
        return
    for u in user_list:
        print(f"{u['name']}, {u['age']} лет, г. {u['city']}")

if __name__ == '__main__':
    print_users('Пользователи из Чебоксар', filter_users(users, city='Чебоксары'))
    print_users('Возраст 22, г. Казань', filter_users(users, age=22, city='Казань'))
