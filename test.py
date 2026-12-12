from functions import search_category
import pytest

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
