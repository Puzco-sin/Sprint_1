types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}

tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}

tickets_types = {}

def deduplicate_tikets(b):  # Тут воспользовался помощью ИИ для поиска решения уникальности в разных спиках среди значений
    seen = set()
    for key, value in b.items():
        unique = []
        for item in value:
            if item not in seen:
                seen.add(item)
                unique.append(item)
        b[key] = unique
    return b

def clas_tikets(a, b):
    tickets_types = dict(zip(a.values(), deduplicate_tikets(b).values()))
    return tickets_types

print(clas_tikets(types,tickets))