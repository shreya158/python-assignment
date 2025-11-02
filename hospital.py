from typing import List, Dict

def search_by_disease(patients: List[Dict], disease: str) -> List[str]:
    found = []
    for p in patients:
        # be tolerant of case
        if p.get("Disease", "").strip().lower() == disease.strip().lower():
            found.append(p.get("Name"))
    return found

if __name__ == "__main__":
    patients = [
        {"Name": "Alice", "Age": 30, "Disease": "Flu"},
        {"Name": "Bob", "Age": 45, "Disease": "Diabetes"},
        {"Name": "Charlie", "Age": 35, "Disease": "Flu"}
    ]
    search_disease = "Flu"
    result = search_by_disease(patients, search_disease)
    print(f"Patients with {search_disease}:", result)
    
