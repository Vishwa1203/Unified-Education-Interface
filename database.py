from pymongo import MongoClient
from pymongo.server_api import ServerApi
import os
from dotenv import load_dotenv

load_dotenv()

class Database:
    def __init__(self):
        self.MONGO_URI = os.environ.get('MONGO_URI', 'mongodb+srv://user123:user123@cluster0.fh3ziuz.mongodb.net/Data?appName=Cluster0')
        
        try:
            self.client = MongoClient(self.MONGO_URI, server_api=ServerApi('1'))
            self.db = self.client['Data']
            self.students = self.db['students']
            self.users = self.db['users']
            self.access_requests = self.db['access_requests']
            self.education_verifications = self.db['education_verifications']
            self.institution_verifications = self.db['institution_verifications']
            self.notifications = self.db['notifications']
            self.audit_logs = self.db['audit_logs']
            
            self._create_indexes()
            
            self.client.admin.command('ping')
            print("[OK] Connected to MongoDB!")
            
        except Exception as e:
            print(f"[ERROR] MongoDB Connection Error: {e}")
            print("[WARN] Using local fallback - some features may not work")

    def _create_indexes(self):
        try:
            # Students collection indexes
            self.students.create_index("uei_id", unique=True)
            self.students.create_index("aadhar", unique=True)
            self.students.create_index("email")
            self.students.create_index("phone")
            self.students.create_index("created_at")
            
            # Users collection indexes
            self.users.create_index("username", unique=True)
            self.users.create_index("email")
            
            # Access requests indexes
            self.access_requests.create_index([("uei_id", 1), ("requester", 1), ("status", 1)])
            self.access_requests.create_index("created_at")
            self.access_requests.create_index("expires_at")
            
            # Education verifications indexes
            self.education_verifications.create_index([("uei_id", 1), ("status", 1)])
            self.education_verifications.create_index([("institution", 1), ("status", 1)])
            self.education_verifications.create_index("created_at")
            
            # Institution verifications indexes
            self.institution_verifications.create_index("username", unique=True)
            self.institution_verifications.create_index("status")
            
            # Notifications indexes
            self.notifications.create_index([("recipient_uei", 1), ("is_read", 1)])
            self.notifications.create_index([("recipient_username", 1), ("is_read", 1)])
            self.notifications.create_index("created_at")
            
            # Audit logs indexes
            self.audit_logs.create_index("timestamp")
            self.audit_logs.create_index([("event_type", 1), ("timestamp", -1)])
            self.audit_logs.create_index([("details.uei_id", 1), ("timestamp", -1)])
            
        except Exception as e:
            print(f"[WARN] Error creating indexes: {e}")

    # ==================== STUDENT METHODS ====================
    
    def get_student_by_uei(self, uei_id):
        return self.students.find_one({"uei_id": uei_id})

    def get_student_by_aadhar(self, aadhar):
        return self.students.find_one({"aadhar": aadhar})

    def create_student(self, student_data):
        return self.students.insert_one(student_data)

    def update_student(self, uei_id, update_data):
        return self.students.update_one({"uei_id": uei_id}, {"$set": update_data})

    def add_activity(self, uei_id, activity):
        return self.students.update_one({"uei_id": uei_id}, {"$push": {"activities": activity}})

    def add_achievement(self, uei_id, achievement):
        return self.students.update_one({"uei_id": uei_id}, {"$push": {"achievements": achievement}})

    def add_certificate(self, uei_id, certificate):
        return self.students.update_one({"uei_id": uei_id}, {"$push": {"certificates": certificate}})

    def delete_student(self, uei_id):
        return self.students.delete_one({"uei_id": uei_id})

    # ==================== USER METHODS ====================
    
    def get_user(self, username):
        return self.users.find_one({"username": username})

    def create_user(self, user_data):
        return self.users.insert_one(user_data)

    def update_user(self, username, update_data):
        return self.users.update_one({"username": username}, {"$set": update_data})

    def delete_user(self, username):
        return self.users.delete_one({"username": username})

    # ==================== STATS METHODS ====================
    
    def get_stats(self):
        return {
            'total_students': self.students.count_documents({}),
            'total_schools': self.users.count_documents({"role": "school"}),
            'total_colleges': self.users.count_documents({"role": "higher_ed"}),
            'total_admins': self.users.count_documents({"role": "admin"}),
            'pending_institution_verifications': self.institution_verifications.count_documents({"status": "pending"}),
            'pending_access_requests': self.access_requests.count_documents({"status": "pending", "requester_role": {"$ne": "public_guest"}}),
            'pending_public_verifications': self.access_requests.count_documents({"status": "pending", "requester_role": "public_guest"}),
            'pending_education_verifications': self.education_verifications.count_documents({"status": "pending_student_approval"})
        }

    def get_recent_students(self, limit=5):
        return list(self.students.find().sort("created_at", -1).limit(limit))

# Create singleton instance
db = Database()
