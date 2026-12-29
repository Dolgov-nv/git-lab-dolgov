users = [
    {'name': 'Алексей', 'age': 20, 'city': 'Чебоксары'},
    {'name': 'Мария', 'age': 22, 'city': 'Казань'},
    {'name': 'Иван', 'age': 22, 'city': 'Москва'},
    {'name': 'Елена', 'age': 19, 'city': 'Чебоксары'}
]

def filter_users(data, **kwargs):
    result = []
    for item in data:
        if all(item.get(k) == v for k, v in kwargs.items()):
            result.append(item)
    return result

if __name__ == '__main__':
    print(filter_users(users, age=22))
