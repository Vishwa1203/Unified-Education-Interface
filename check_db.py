from database import db

def check_db():
    print("--- USERS ---")
    users = list(db.users.find())
    for u in users:
        print(f"Username: {u['username']}, Role: {u['role']}, Password: {u['password']}")
    
    print("\n--- STUDENTS ---")
    students = list(db.students.find())
    for s in students:
        print(f"UEI ID: {s['uei_id']}, Name: {s['name']}, Password: {s['password']}")

if __name__ == "__main__":
    check_db()
