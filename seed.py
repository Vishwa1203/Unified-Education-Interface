#!/usr/bin/env python3
"""
Seed script to initialize test data for UEI System
"""
from database import db
from werkzeug.security import generate_password_hash
from datetime import datetime

def seed_users():
    """Seed initial users (school, college, admin)"""
    # Clear existing users
    db.users.delete_many({})
    db.institution_verifications.delete_many({})
    
    users = [
        {
            "username": "school_admin",
            "password_hash": generate_password_hash("password123"),
            "password": "password123",  # Legacy
            "role": "school",
            "full_name": "Delhi Public School",
            "email": "school@uei.edu",
            "created_at": datetime.now(),
            "is_active": True,
            "is_verified": True  # Auto-verify for demo
        },
        {
            "username": "college_admin",
            "password_hash": generate_password_hash("password123"),
            "password": "password123",
            "role": "higher_ed",
            "full_name": "St. Stephen's College",
            "email": "college@uei.edu",
            "created_at": datetime.now(),
            "is_active": True,
            "is_verified": True  # Auto-verify for demo
        },
        {
            "username": "super_admin",
            "password_hash": generate_password_hash("admin123"),
            "password": "admin123",
            "role": "admin",
            "full_name": "System Administrator",
            "email": "admin@uei.edu",
            "created_at": datetime.now(),
            "is_active": True,
            "is_verified": True
        }
    ]
    
    db.users.insert_many(users)
    
    # Also seed institution verifications
    inst_verifications = [
        {
            "username": "school_admin",
            "full_name": "Delhi Public School",
            "email": "school@uei.edu",
            "role": "school",
            "status": "verified",
            "submitted_at": datetime.now(),
            "verified_at": datetime.now()
        },
        {
            "username": "college_admin",
            "full_name": "St. Stephen's College",
            "email": "college@uei.edu",
            "role": "higher_ed",
            "status": "verified",
            "submitted_at": datetime.now(),
            "verified_at": datetime.now()
        }
    ]
    db.institution_verifications.insert_many(inst_verifications)
    
    print("[OK] Users seeded successfully!")
    print("\n--- Login Credentials ---")
    print("School:   school_admin / password123")
    print("College:  college_admin / password123")
    print("Admin:    super_admin / admin123")
    print("------------------------\n")

def seed_sample_students():
    """Seed sample student data"""
    # Clear existing students
    db.students.delete_many({})
    db.access_requests.delete_many({})
    db.education_verifications.delete_many({})
    db.notifications.delete_many({})
    
    students = [
        {
            "name": "Rahul Sharma",
            "dob": "2005-05-15",
            "parents_name": "Mr. & Mrs. Sharma",
            "aadhar": "123456789012",
            "phone": "9876543210",
            "email": "rahul@example.com",
            "address": "123 Main Street, Delhi",
            "gender": "Male",
            "uei_id": "UEI-2024-A1B2C",
            "password": "15052005",
            "password_hash": generate_password_hash("15052005"),
            "class_10": {
                "marks": 92.5,
                "roll_no": "1001",
                "school_name": "school_admin",
                "year": 2024,
                "is_verified": True
            },
            "academic_history": [
                {
                    "institution": "college_admin",
                    "course": "Intermediate 1st Year",
                    "marks": "85%",
                    "year": "2024-25",
                    "semester": "1st Semester",
                    "status": "Active",
                    "is_verified": True,
                    "verified_at": datetime.now()
                }
            ],
            "activities": [
                {
                    "title": "Science Club Member",
                    "description": "Active member of school science club",
                    "category": "Academic",
                    "date": "2023-08-15",
                    "created_at": datetime.now(),
                    "is_verified": True
                }
            ],
            "achievements": [
                {
                    "title": "Science Olympiad Gold",
                    "description": "State level science olympiad winner",
                    "category": "Academic",
                    "date": "2024-01-20",
                    "created_at": datetime.now(),
                    "is_verified": True
                }
            ],
            "certificates": [
                {
                    "title": "Class 10 Marksheet",
                    "filename": "sample_cert.pdf",
                    "filepath": "uploads/documents/sample.pdf",
                    "uploaded_at": datetime.now(),
                    "verification_status": "verified",
                    "verified_by": "school_admin",
                    "verification_date": datetime.now()
                }
            ],
            "feedback": [
                {
                    "institution": "college_admin",
                    "course": "Intermediate 1st Year",
                    "feedback": "Excellent academic performance and discipline.",
                    "date": "2024-12-01"
                }
            ],
            "created_at": datetime.now(),
            "updated_at": datetime.now()
        },
        {
            "name": "Priya Patel",
            "dob": "2006-03-20",
            "parents_name": "Mr. & Mrs. Patel",
            "aadhar": "987654321098",
            "phone": "9876543211",
            "email": "priya@example.com",
            "address": "456 Park Avenue, Mumbai",
            "gender": "Female",
            "uei_id": "UEI-2024-X9Y8Z",
            "password": "20032006",
            "password_hash": generate_password_hash("20032006"),
            "class_10": {
                "marks": 95.0,
                "roll_no": "1002",
                "school_name": "school_admin",
                "year": 2024,
                "is_verified": True
            },
            "academic_history": [],
            "activities": [],
            "achievements": [],
            "certificates": [],
            "feedback": [],
            "created_at": datetime.now(),
            "updated_at": datetime.now()
        },
        {
            "name": "Demo Student",
            "dob": "2000-01-01",
            "parents_name": "Demo Parent",
            "aadhar": "000000000000",
            "phone": "9999999999",
            "email": "demo@example.com",
            "address": "123 Demo Street, Demo City",
            "gender": "Other",
            "uei_id": "DEMO-2026-STUDENT",
            "password": "demo123",
            "password_hash": generate_password_hash("demo123"),
            "class_10": {
                "marks": 100.0,
                "roll_no": "DEMO-001",
                "school_name": "school_admin",
                "year": 2026,
                "is_verified": True
            },
            "academic_history": [],
            "activities": [],
            "achievements": [],
            "certificates": [],
            "feedback": [],
            "created_at": datetime.now(),
            "updated_at": datetime.now()
        }
    ]
    
    db.students.insert_many(students)
    
    # Create a sample approved access request for demo
    access_request = {
        "uei_id": "UEI-2024-A1B2C",
        "student_name": "Rahul Sharma",
        "requester": "college_admin",
        "requester_role": "higher_ed",
        "requester_name": "St. Stephen's College",
        "request_type": "view",
        "purpose": "Academic record verification and course enrollment",
        "status": "approved",
        "created_at": datetime.now(),
        "updated_at": datetime.now()
    }
    db.access_requests.insert_one(access_request)
    
    print(f"[OK] {len(students)} sample students seeded!")
    print(f"   Rahul Sharma - UEI: UE-2024-A1B2C / Pass: 15052005")
    print(f"   Priya Patel  - UEI: UE-2024-X9Y8Z / Pass: 20032006\n")

def main():
    print("="*50)
    print("  UEI System - Database Seeding")
    print("="*50 + "\n")
    
    try:
        seed_users()
        seed_sample_students()
        print("[OK] Database seeding completed successfully!")
        print(">> You can now start the application with: python app.py")
        print("="*50 + "\n")
    except Exception as e:
        print(f"[ERROR] Error seeding database: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
