from functions import (search_category, search_most_affordable_item,average_cost, sort_by_price, add, load_json_data,)

products = [
    {"name": "Laptop", "price": 75000, "category": "electronics"},
    {"name": "Phone", "price": 45000, "category": "electronics"},
    {"name": "Book", "price": 1500, "category": "education"},
    {"name": "Mouse", "price": 2500, "category": "electronics"},
]

def test_search_category():
    right_answer = [{"name": "Laptop", "price": 75000, "category": "electronics"},
    {"name": "Phone", "price": 45000, "category": "electronics"},
    {"name": "Mouse", "price": 2500, "category": "electronics"},
    ]
    assert search_category(product_list=products, category="electronics") == right_answer

def test_search_most_affordable_item():
    assert search_most_affordable_item(product_list=products) == {"name": "Book", "price": 1500, "category": "education"}

def test_average_cost():
    assert average_cost(product_list=products) == 31000.0

def test_sort_by_price_up():
    right_answer = [{'name': 'Book', 'price': 1500, 'category': 'education'}, 
                    {'name': 'Mouse', 'price': 2500, 'category': 'electronics'}, 
                    {'name': 'Phone', 'price': 45000, 'category': 'electronics'}, 
                    {'name': 'Laptop', 'price': 75000, 'category': 'electronics'}]
    assert sort_by_price(product_list=products, sort="up") == right_answer

def test_sort_by_price_down():
    right_answer = [{'name': 'Laptop', 'price': 75000, 'category': 'electronics'}, 
                    {'name': 'Phone', 'price': 45000, 'category': 'electronics'}, 
                    {'name': 'Mouse', 'price': 2500, 'category': 'electronics'}, 
                    {'name': 'Book', 'price': 1500, 'category': 'education'}]
    assert sort_by_price(product_list=products, sort="down") == right_answer    


def test_add():
    new_item = {'name': 'Phone', 'price': 150000, 'category': 'electronics'}
    right_anser = [{"name": "Laptop", "price": 75000, "category": "electronics"},
    {"name": "Phone", "price": 45000, "category": "electronics"},
    {"name": "Book", "price": 1500, "category": "education"},
    {"name": "Mouse", "price": 2500, "category": "electronics"},
    {'name': 'Phone', 'price': 150000, 'category': 'electronics'}
    ]
    assert add(catalog=products, new_item=new_item) == right_anser


def test_load_json_data():
    assert load_json_data("example.json") == {'name': 'Laptop', 'price': 75000, 'category': 'electronics'}