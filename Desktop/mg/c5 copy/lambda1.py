employees = {
    "Charan": 95,
    "Rahul": 80,
    "Ujwal": 92
}

bonus = lambda score: 5000 if score >= 90 else 2000


for name, score in employees.items():
    print(name, bonus(score))