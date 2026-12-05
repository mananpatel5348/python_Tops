"""
real world type
"""

sales_report = [
    ("sony tv",122000),
    ("iphone 18",79000),
    ("Hp laptop",55000),
    ("iphone 17",65000)
]

result = list(filter(lambda product : product[1] >= 60000, sales_report))
print(result)