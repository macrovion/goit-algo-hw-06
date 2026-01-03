import networkx as nx


G = nx.Graph()

red_line = ["Академмістечко", "Житомирська", "Святошин", "Нивки", "Берестейська",
            "Шулявська", "Політехнічний інститут", "Вокзальна", "Університет",
            "Театральна", "Хрещатик", "Арсенальна", "Дніпро", "Гідропарк",
            "Лівобережна", "Дарниця", "Чернігівська", "Лісова"]

blue_line = ["Героїв Дніпра", "Мінська", "Оболонь", "Почайна", "Тараса Шевченка",
             "Контрактова площа", "Поштова площа", "Майдан Незалежності",
             "Площа Українських Героїв", "Олімпійська", "Палац 'Україна'",
             "Либідська", "Деміївська", "Голосіївська", "Васильківська",
             "Виставковий центр", "Іподром", "Теремки"]

green_line = ["Сирець", "Дорогожичі", "Лук'янівська", "Золоті ворота", "Палац спорту",
              "Кловська", "Печерська", "Звіринецька", "Видубичі", "Славутич",
              "Осокорки", "Позняки", "Харківська", "Вирлиця", "Бориспільська",
              "Червоний хутір"]

def add_line(graph, stations):
    for i in range(len(stations) - 1):
        graph.add_edge(stations[i], stations[i+1])

add_line(G, red_line)
add_line(G, blue_line)
add_line(G, green_line)

transfers = [("Театральна", "Золоті ворота"), ("Хрещатик", "Майдан Незалежності"), ("Площа Українських Героїв", "Палац спорту")]
G.add_edges_from(transfers)



start_station = "Героїв Дніпра"
end_station = "Лівобережна"

print(f"--- Пошук шляху: {start_station} -> {end_station} ---\n")

# BFS

try:
    bfs_path = nx.shortest_path(G, source=start_station, target=end_station)
    print(f"BFS (Найкоротший шлях, {len(bfs_path)-1} кроків):")
    print(" -> ".join(bfs_path))
except nx.NetworkXNoPath:
    print("Шлях BFS не знайдено.")

print("\n" + "="*50 + "\n")

# DFS 

try:
    # будуємо дерево шляхів, використовуючи DFS
    dfs_tree = nx.dfs_tree(G, source=start_station)
    # Знаходимо шлях у цьому дереві до цільової точки
    dfs_path = nx.shortest_path(dfs_tree, source=start_station, target=end_station)
    
    print(f"DFS (Шлях 'у глибину', {len(dfs_path)-1} кроків):")
    print(" -> ".join(dfs_path))
except nx.NetworkXNoPath:
    print("Шлях DFS не знайдено.")


