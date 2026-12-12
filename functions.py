import json
import logging

logging.basicConfig(level=logging.DEBUG, encoding="utf-8", format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S', filename="logs.log", filemode='a')


products = [
    {"name": "Laptop", "price": 75000, "category": "electronics"},
    {"name": "Phone", "price": 45000, "category": "electronics"},
    {"name": "Book", "price": 1500, "category": "education"},
    {"name": "Mouse", "price": 2500, "category": "electronics"},
]


def search_category(product_list:list, category:str)->list:
    category_items = [] # Сюда добавляем интересуемые продукты
    try:
        for item in product_list:
            if item["category"] == category:
                category_items.append(item)

        if category_items == []: raise ValueError
    except ValueError as e:
        logging.error(f"{e}: Не было найдено товара с подходящего под категорию {category}")

    return category_items


def search_most_affordable_item(product_list:list)->dict:
    try:
        prices = []
        for item in product_list:
            prices.append(item["price"])
        lowest_price = min(prices)
        
        affordable_item = None
        for item in product_list:
            if item["price"] == lowest_price:
                affordable_item = item
                break

        return affordable_item
    except:
        logging.error(f"Были введены неверные входные данные {product_list}")


def average_cost(product_list:list)->float:
    try:    
        summ = 0
        for item in product_list:
            summ += item["price"]

        average_price = summ / len(product_list)

        return average_price
    except:
        logging.error(f"Были введены неверные входные данные {product_list}")


def sort_by_price(product_list:list, sort:str = None)->list:
    try:    
        # Возрастание
        if sort == "up" or sort == None:
            prices = []
            for item in product_list:
                prices.append(item["price"])
            prices = sorted(prices)
        
        #Убывание
        elif sort == "down":
            prices = []
            for item in product_list:
                prices.append(item["price"])
            prices = sorted(prices, reverse=True)

        result = []
        for j in prices:
            for item in product_list:
                if item["price"] == j:
                    result.append(item)
                    break

        return result
    except:
        logging.error(f"Были введены неверные входные данные {product_list}")


def add(catalog=list, new_item=dict)->list:
    try:
        if not all([new_item.keys()==products[0].keys()]):
            raise TypeError()
        if not all([isinstance(catalog, list), isinstance(new_item["name"], str), isinstance(new_item["price"], int), isinstance(new_item["category"], str)]): # type: ignore
            raise AttributeError()
        catalog.append(new_item)
    
    except TypeError as e:
        logging.error(f"{type(e).__name__}: Не был введён один из параметров товара")
    except AttributeError as e:
        logging.error(f"{type(e).__name__}: Был не правильно введён один из параметров")
    except:
        logging.error("Неизвестная ошибка")
    return catalog


def load_json_data(json_data:str)->dict | list:
    with open(json_data, "r", encoding="utf-8") as f:
        data = json.load(f)

    return data


