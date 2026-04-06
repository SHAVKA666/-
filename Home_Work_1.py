def read_one_dish(file):
    dish_name = file.readline().strip()
    while dish_name == '':
        dish_name = file.readline().strip()
    if dish_name == '':
        return None
    quantity_line = file.readline().strip()
    ingredients_count = int(quantity_line)
    ingredients = []
    for i in range(ingredients_count):
        ingredient_line = file.readline().strip()
        ingredient_name, quantity, measure = ingredient_line.split(' | ')
        quantity = int(quantity)
        ingredient_dict = {
            'ingredient_name': ingredient_name,
            'quantity': quantity,
            'measure': measure
        }
        ingredients.append(ingredient_dict)
    
    return dish_name, ingredients


try:
    with open('recipes.txt', encoding='utf-8') as cook_book:
        cook_book_dict = {}
        while True:
            result = read_one_dish(cook_book)
            if result is None:
                break
            dish_name, ingredients = result
            cook_book_dict[dish_name] = ingredients
        print(f"Всего блюд в книге: {len(cook_book_dict)}")
        print(cook_book_dict)  
except FileNotFoundError:
    print("Файл не найден! Создайте файл recipes.txt")





