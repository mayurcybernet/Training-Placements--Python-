import csv
with open(r"C:\Users\hp\Documents\Training Placements (Python)\departments.csv", newline='') as file:
    data = csv.reader(file)

    for row in data:
        print(row)