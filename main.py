"""UST Trainee Project -- production-ready CLI"""

def main():
    print("Inside main funcrtion")
    get_batch_info()
    summary()

def get_batch_info():
    return {"batch_name": "Batch 1 Training", "trainee_count": 4, "start_date": "2026-11-11"}

def summary():
    return "The Batch 1 Training has 4 trainees and starts at 11th nov 2026"

if __name__ == "__main__":
    main()