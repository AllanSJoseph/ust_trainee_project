"""UST Trainee Project -- production-ready CLI"""

def main():
    print("Inside main funcrtion")
    get_batch_info()

def get_batch_info():
    return {"batch_name": "Batch 1 Training", "trainee_count": 4, "start_date": "2026-11-11"}


if __name__ == "__main__":
    main()