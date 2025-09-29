from typing import List, Dict
from dataclasses import dataclass


@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int


@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    # Перетворимо словники у dataclass для зручності
    jobs = [PrintJob(**job) for job in print_jobs]
    max_volume = constraints["max_volume"]
    max_items = constraints["max_items"]

    # Жадібне сортування за пріоритетом (1 → 2 → 3)
    jobs.sort(key=lambda x: x.priority)

    print_order = []
    total_time = 0

    # Групуємо завдання для одночасного друку
    i = 0
    while i < len(jobs):
        group_volume = 0
        group_jobs = []
        j = i
        while j < len(jobs):
            if len(group_jobs) < max_items and group_volume + jobs[j].volume <= max_volume:
                group_jobs.append(jobs[j])
                group_volume += jobs[j].volume
                j += 1
            else:
                break
        # Додаємо у фінальний порядок і сумуємо час
        print_order.extend([job.id for job in group_jobs])
        if group_jobs:
            total_time += max(job.print_time for job in group_jobs)
        i = j

    return {
        "print_order": print_order,
        "total_time": total_time
    }


# Тестування
def test_printing_optimization():
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}
    ]
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]
    constraints = {"max_volume": 300, "max_items": 2}

    print("Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок друку: {result1['print_order']}")
    print(f"Загальний час: {result1['total_time']} хвилин\n")

    print("Тест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок друку: {result2['print_order']}")
    print(f"Загальний час: {result2['total_time']} хвилин\n")

    print("Тест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок друку: {result3['print_order']}")
    print(f"Загальний час: {result3['total_time']} хвилин")


if __name__ == "__main__":
    test_printing_optimization()
