def add(my_list, num, string):
    my_list[4] = 10
    print(f"id list_one = {id(list_one)}")
    num = 4
    print(f"id i = {id(num)}")
    string = "321"
    print(f"id string = {id(string)}")


list_one = [1, 2, 3, 4, 5]
print(list_one)
print(f"id list_one = {id(list_one)}")
list_two = [5, 4, 3, 2, 1]
i = 2
print(i)
print(f"id i = {id(i)}")
string = "123"
print(string)
print(f"id string = {id(string)}")
print("----------------")
add(list_one, i, string)

print("---------------")
print(f"id list_one = {id(list_one)}")
print(f"id i = {id(i)}")
print(f"id string = {id(string)}")

print(list_one)
print(i)
print(string)


def package_weight(weight, /, count=1, *, packaging=0):
    return weight * count + packaging


assert package_weight(2) == 2
assert package_weight(2, 3) == 6
assert package_weight(2, count=3, packaging=1) == 7

assert package_weight(10, 3, packaging=3) == 33
assert package_weight(10, packaging=3, count=3) == 33

# assert package_weight(weight=10, 2, packaging=2) == 33
# assert package_weight(10, 3, 3) == 33


def total_letters(*names):
    if len(names) == 0:
        return 0
    num = 0
    for name in names:
        num += len(name)
    return num


assert total_letters() == 0
assert total_letters("Кот") == 3
assert total_letters("Кот", "Дом", "") == 6

assert total_letters("sdad", "131", "31f") == 10


def stock_card(code, **fields):
    code = {"code": code}
    for key, value in fields.items():
        code[key] = value
    return code


assert stock_card("A1") == {"code": "A1"}
assert stock_card("A1", quantity=5) == {"code": "A1", "quantity": 5}
assert stock_card("Т5", quantity=13) == {"code": "Т5", "quantity": 13}
assert stock_card("B2", quantity=10, shelf="R3") == {
    "code": "B2",
    "quantity": 10,
    "shelf": "R3",
}

from typing import TypedDict


class Product(TypedDict):
    name: str
    category: str
    quantity: int


a: Product = {"name": "Мышь", "category": "Периферия", "quantity": 4}
b: Product = {"name": "Клавиатура", "category": "Периферия", "quantity": 10}
c: Product = {"name": "Монитор", "category": "Экраны", "quantity": 8}
source: list[Product] = [a, b]
destination: list[Product] = [c]
categories = {"Периферия"}
min_quantity = 10



def move_products(source, destination) :
    """Переносит подходящие товары из source в конец destination.
        Сигнатура: move_products(source: list[Product], destination: list[Product]) -> list[Product]
        Что получает: два списка словарей Product (name, category, quantity);
                      параметры отбора categories и min_quantity должны быть заданы глобально в коде.
        Что возвращает: тот же объект destination с добавленными товарами.
        Что меняет: убирает товары из source и добавляет в destination.
        Пример: source=[{"name":"Мышь","category":"Периферия","quantity":4}],
                destination=[] -> source=[], destination=[{"name":"Мышь",...}].
        Предполагаем, что типы аргументов правильные.
    """
    for product in source[:]:
        if min_quantity >= product["quantity"] and product["category"] in categories:
            source.remove(product)
            destination.append(product)
    return destination


move_products(source, destination)
print(source)
print(destination)


def run_tests():
    source = [
        {"name": "Мышь", "category": "Периферия", "quantity": 4},
    ]
    destination = [
        {"name": "Монитор", "category": "Экраны", "quantity": 8},
    ]
    move_products(source, destination)
    assert source == []
    assert destination == [
        {"name": "Монитор", "category": "Экраны", "quantity": 8},
        {"name": "Мышь", "category": "Периферия", "quantity": 4},
    ]

    source = [
        {"name": "Мышь", "category": "Периферия", "quantity": 4},
        {"name": "Клавиатура", "category": "Периферия", "quantity": 2},
        {"name": "Коврик", "category": "Периферия", "quantity": 1},
    ]
    destination = []
    move_products(source, destination)
    assert source == []
    assert destination == [
        {"name": "Мышь", "category": "Периферия", "quantity": 4},
        {"name": "Клавиатура", "category": "Периферия", "quantity": 2},
        {"name": "Коврик", "category": "Периферия", "quantity": 1},
    ]

    source = [
        {"name": "Монитор", "category": "Экраны", "quantity": 8},
        {"name": "Мышь", "category": "Периферия", "quantity": 99},
    ]
    destination = [
        {"name": "Клавиатура", "category": "Периферия", "quantity": 100},
    ]
    src_before = source[:]
    dst_before = destination[:]
    move_products(source, destination)
    assert source == src_before
    assert destination == dst_before

    source = []
    destination = [
        {"name": "Монитор", "category": "Экраны", "quantity": 8},
    ]
    move_products(source, destination)
    assert source == []
    assert destination == [
        {"name": "Монитор", "category": "Экраны", "quantity": 8},
    ]

    source = [
        {"name": "Мышь", "category": "Периферия", "quantity": 4},
    ]
    destination = [
        {"name": "Коврик", "category": "Периферия", "quantity": 1},
    ]
    result = move_products(source, destination)
    assert source == []
    assert destination == [
        {"name": "Коврик", "category": "Периферия", "quantity": 1},
        {"name": "Мышь", "category": "Периферия", "quantity": 4},
    ]
    assert result is destination

    source = [
        {"name": "Клавиатура", "category": "Периферия", "quantity": 10},
        {"name": "Коврик", "category": "Периферия", "quantity": 11},
    ]
    destination = []
    move_products(source, destination)
    assert source == [
        {"name": "Коврик", "category": "Периферия", "quantity": 11},
    ]
    assert destination == [
        {"name": "Клавиатура", "category": "Периферия", "quantity": 10},
    ]

    print("Все тесты пройдены")


run_tests()
