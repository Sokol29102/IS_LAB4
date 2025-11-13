from typing import Dict, List

COLORS = ["red", "green", "blue"] #кольори
NEIGHBORS: Dict[str, List[str]] = {
    "A": ["B", "C"],
    "B": ["A", "C", "D"],
    "C": ["A", "B", "D"],
    "D": ["B", "C"],
}

def is_valid(region: str, color: str, assignment: Dict[str, str]) -> bool: #дивимось чи підходить кольор
    for neighbor in NEIGHBORS[region]: #беремо всіх сусідів
        if assignment.get(neighbor) == color: #дивимось чи є такий колір
            return False
    return True

def backtrack(order: List[str], assignment: Dict[str, str]) -> Dict[str, str] | None:
    if not order:
        return assignment #якщо ордер вже порожній (типу все зробило) то повертаємо assignment як відповідь
    region = order[0]
    for color in COLORS: #перевіряє всі можливі кольори (тут саме перебирає кольори)
        if is_valid(region, color, assignment): #оце перевіряє чи можна дати колір неідентичний до сусідів
            assignment[region] = color #і якщо можна то тимчасово фіксуємо
            result = backtrack(order[1:], assignment) #дивиться області які ще залишились непризначеними
            if result is not None:
                return result #і повертаємо відповідь якщо все норм
            assignment.pop(region) #а якщо ні то відповіді нема
    return None

regions = list(NEIGHBORS.keys())
solution = backtrack(regions, {})
print(solution)
