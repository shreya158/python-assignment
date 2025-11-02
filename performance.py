from typing import Dict, List, Tuple

class Student:
    def __init__(self, name: str, marks: List[float]):
        self.name = name
        self.marks = marks

    def average(self) -> float:
        if not self.marks:
            return 0.0
        return sum(self.marks) / len(self.marks)

def average_marks(students: Dict[str, List[float]]) -> Dict[str, float]:
    averages = {}
    for name, marks in students.items():
        avg = round((sum(marks) / len(marks)) if marks else 0.0, 2)
        averages[name] = avg
    return averages

def top_performer(students: Dict[str, List[float]]) -> str:
    if not students:
        return ""
    best = None
    best_avg = -1
    for name, marks in students.items():
        avg = (sum(marks) / len(marks)) if marks else 0.0
        if avg > best_avg:
            best_avg = avg
            best = name
    return best

if __name__ == "__main__":
    students = {"John": [85, 78, 92], "Alice": [88, 79, 95], "Bob": [70, 75, 80]}
    averages = average_marks(students)
    top = top_performer(students)
    print("Average Marks:", averages)
    print("Top Performer:", top)
    
