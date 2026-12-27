import py_test

# 1
def to_upper(text):
    return text.upper()

@py_test.mark.parametrize("text, result", [
    ('hello', 'HELLO'),
    ('python', 'PYTHON'),
    ('a', 'A')
])

def test_upper(text, result):
    assert to_upper(text) == result

# 2
def is_positive(num):
    if num > 0:
        return True
    else:
        return False

@py_test.mark.parametrize("num, result", [
    (5,True),
    (0,False),
    (-3,False)
])

def test_is_positive(num, result):
    assert is_positive(num) == result

# 3
def get_sum(numbers):
    total = 0
    for num in numbers:
        total = total + num
    return total

@py_test.mark.parametrize("numbers, result", [
    ([1,2,3], 6),
    ([10,20], 30),
    ([], 0),
    ([-5,5], 0)
])

def test_sum(numbers, result):
    assert get_sum(numbers) == result

# 4
def get_value(my_dict, key):
    if key in my_dict:
        return my_dict[key]
    else:
        return 'Нет ключа'

@py_test.mark.parametrize("my_dict, key, result", [
    ({'name': 'Ivan'}, 'name', 'Ivan'),
    ({'name': 'Ivan'}, 'age', 'Нет ключа'),
    ({'a': 1, 'b': 2}, 'b', 2)
])

def test_get_value(my_dict, key, result):
    assert get_value(my_dict, key) == result

# 5
def multiply(a, b):
    return a * b

@py_test.mark.parametrize("a, b, result", [
    (2,3,6),
    (5,5,25),
    (0,10,0),
    (-3,4,-12)
])

def test_multiply(a, b, result):
    assert multiply(a, b) == result

# 6
def square(num):
    return num * num

@py_test.mark.parametrize("num, result", [
    (2,4),
    (0,0),
    (-3,9),
    (10,100)
])

def test_square(num, result):
    assert square(num) == result

# 7
def get_greeting(name):
    return f'Hello, {name}!'

@py_test.mark.parametrize("name, result", [
    ('Ivan', 'Hello, Ivan!'),
    ('Anna', 'Hello, Anna!'),
    ('Oleg', 'Hello, Oleg!')
])

def test_greeting(name, result):
    assert get_greeting(name) == result

# 8
def is_even(num):
    if num % 2 == 0:
        return True
    else:
        return False

@py_test.mark.parametrize("num, result", [
    (2,True),
    (3,False),
    (0,True),
    (-4,True)
])

def test_is_even(num, result):
    assert is_even(num) == result

# 9
def get_max(numbers):
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num

@py_test.mark.parametrize("numbers, result", [
    ([1,2,3], 3),
    ([-5,-2,-10], -2),
    ([42], 42),
    ([100,200,50], 200)
])

def test_max(numbers, result):
    assert get_max(numbers) == result

# 10
def get_length(text):
    return len(text)

@py_test.mark.parametrize("text, result", [
    ('python',6),
    ('',0),
    ('hello',5),
    ('a',1)
])

def test_length(text,result):
    assert get_length(text) == result