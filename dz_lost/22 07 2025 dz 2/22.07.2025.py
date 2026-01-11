import csv
import json

data = []
product_sales = {}
store_sales = {}

with open("sales_data.csv", encoding="utf-8") as file:
    reader = csv.reader(file)

    for row in reader:
        if row[0] == "Date":
            continue
        data.append(row)

date = input("Введите дату (YYYY-MM-DD): ")

for row in data:
    if row[0] == date:
        store = row[1]
        product = row[2]
        price = float(row[3])
        quantity = int(row[4])

        if product not in product_sales:
            product_sales[product] = 0
        product_sales[product] += quantity

        if store not in store_sales:
            store_sales[store] = 0
        store_sales[store] += price * quantity

best_store = ""
max_sales = 0

for store in store_sales:
    if store_sales[store] > max_sales:
        max_sales = store_sales[store]
        best_store = store

print(f"Наибольшие продажи за {date}: {best_store} с объёмом продаж {int(max_sales)}")

result = {date: []}

for product in product_sales:
    result[date].append({
        "product": product,
        "total_sales": product_sales[product]
    })

with open("report.json", "w", encoding="utf-8") as file:
    json.dump(result, file, indent=4, ensure_ascii=False)

print("Отчёт сохранён в report.json")
