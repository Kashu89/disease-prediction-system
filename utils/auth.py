# # ============================================================
# # AUTHENTICATION SYSTEM - User registration, login, session
# # ============================================================

# import json
# import os
# import hashlib
# import uuid
# from datetime import datetime

# # File to store user data (acts as our simple database)
# USERS_FILE = "data/users.json"
# HISTORY_FILE = "data/prediction_history.json"

# def ensure_data_files():
#     """Make sure data directory and files exist."""
#     os.makedirs("data", exist_ok=True)
    
#     if not os.path.exists(USERS_FILE):
#         # Create default admin user
#         admin_password = hash_password("admin123")
#         default_users = {
#             "admin": {
#                 "user_id": str(uuid.uuid4()),
#                 "username": "admin",
#                 "password": admin_password,
#                 "email": "admin@medipredict.com",
#                 "full_name": "System Administrator",
#                 "role": "admin",
#                 "created_at": datetime.now().isoformat(),
#                 "age": 30,
#                 "gender": "Other"
#             }
#         }
#         save_json(USERS_FILE, default_users)
    
#     if not os.path.exists(HISTORY_FILE):
#         save_json(HISTORY_FILE, [])

# def hash_password(password: str) -> str:
#     """Hash password using SHA-256."""
#     return hashlib.sha256(password.encode()).hexdigest()

# def load_json(filepath: str):
#     """Load JSON data from file."""
#     try:
#         with open(filepath, "r") as f:
#             return json.load(f)
#     except (FileNotFoundError, json.JSONDecodeError):
#         return {}

# def save_json(filepath: str, data):
#     """Save data to JSON file."""
#     os.makedirs(os.path.dirname(filepath), exist_ok=True)
#     with open(filepath, "w") as f:
#         json.dump(data, f, indent=2, default=str)

# def register_user(username: str, password: str, email: str, 
#                   full_name: str, age: int, gender: str) -> tuple[bool, str]:
#     """
#     Register a new user.
#     Returns (success: bool, message: str)
#     """
#     ensure_data_files()
#     users = load_json(USERS_FILE)
    
#     # Validation
#     if not username or len(username) < 3:
#         return False, "Username must be at least 3 characters long."
    
#     if not password or len(password) < 6:
#         return False, "Password must be at least 6 characters long."
    
#     if not email or "@" not in email:
#         return False, "Please enter a valid email address."
    
#     if not full_name:
#         return False, "Full name is required."
    
#     if username.lower() in [u.lower() for u in users.keys()]:
#         return False, f"Username '{username}' already exists. Please choose another."
    
#     # Check email uniqueness
#     for user_data in users.values():
#         if user_data.get("email", "").lower() == email.lower():
#             return False, "An account with this email already exists."
    
#     # Create new user
#     users[username] = {
#         "user_id": str(uuid.uuid4()),
#         "username": username,
#         "password": hash_password(password),
#         "email": email,
#         "full_name": full_name,
#         "role": "user",
#         "created_at": datetime.now().isoformat(),
#         "age": age,
#         "gender": gender
#     }
    
#     save_json(USERS_FILE, users)
#     return True, f"Account created successfully! Welcome, {full_name}!"

# def login_user(username: str, password: str) -> tuple[bool, str, dict]:
#     """
#     Authenticate user login.
#     Returns (success: bool, message: str, user_data: dict)
#     """
#     ensure_data_files()
#     users = load_json(USERS_FILE)
    
#     if not username or not password:
#         return False, "Please enter both username and password.", {}
    
#     if username not in users:
#         return False, "Invalid username or password.", {}
    
#     user = users[username]
    
#     if user["password"] != hash_password(password):
#         return False, "Invalid username or password.", {}
    
#     # Return user data (without password)
#     user_data = {k: v for k, v in user.items() if k != "password"}
#     return True, f"Welcome back, {user['full_name']}!", user_data

# def get_all_users() -> list:
#     """Get all users (for admin use)."""
#     ensure_data_files()
#     users = load_json(USERS_FILE)
#     return [
#         {k: v for k, v in user.items() if k != "password"}
#         for user in users.values()
#     ]

# def save_prediction(user_id: str, username: str, symptoms: list, predictions: list):
#     """Save a prediction to history."""
#     ensure_data_files()
#     history = load_json(HISTORY_FILE)
#     if not isinstance(history, list):
#         history = []
    
#     record = {
#         "record_id": str(uuid.uuid4()),
#         "user_id": user_id,
#         "username": username,
#         "timestamp": datetime.now().isoformat(),
#         "symptoms": symptoms,
#         "predictions": [
#             {
#                 "disease": p["disease"],
#                 "confidence": p["confidence"],
#                 "severity": p["data"]["severity"]
#             }
#             for p in predictions[:3]
#         ],
#         "top_prediction": predictions[0]["disease"] if predictions else "No match found"
#     }
    
#     history.append(record)
#     save_json(HISTORY_FILE, history)
#     return record["record_id"]

# def get_user_history(username: str) -> list:
#     """Get prediction history for a specific user."""
#     ensure_data_files()
#     history = load_json(HISTORY_FILE)
#     if not isinstance(history, list):
#         return []
#     return [r for r in history if r.get("username") == username]

# def get_all_history() -> list:
#     """Get all prediction history (admin only)."""
#     ensure_data_files()
#     history = load_json(HISTORY_FILE)
#     if not isinstance(history, list):
#         return []
#     return history

# def delete_user_history(username: str):
#     """Delete prediction history for a user."""
#     ensure_data_files()
#     history = load_json(HISTORY_FILE)
#     if not isinstance(history, list):
#         return
#     history = [r for r in history if r.get("username") != username]
#     save_json(HISTORY_FILE, history)

# def update_user_profile(username: str, updates: dict) -> tuple[bool, str]:
#     """Update user profile information."""
#     ensure_data_files()
#     users = load_json(USERS_FILE)
    
#     if username not in users:
#         return False, "User not found."
    
#     # Fields that can be updated
#     allowed_fields = ["email", "full_name", "age", "gender"]
#     for field in allowed_fields:
#         if field in updates:
#             users[username][field] = updates[field]
    
#     # Handle password change
#     if "new_password" in updates and updates["new_password"]:
#         if len(updates["new_password"]) < 6:
#             return False, "New password must be at least 6 characters."
#         users[username]["password"] = hash_password(updates["new_password"])
    
#     save_json(USERS_FILE, users)
#     return True, "Profile updated successfully!"






# ============================================================
# AUTHENTICATION SYSTEM - User registration, login, session
# ============================================================

import json
import os
import hashlib
import uuid
from datetime import datetime

# File to store user data (acts as our simple database)
# Use absolute path so files are always found regardless of working directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
USERS_FILE = os.path.join(DATA_DIR, "users.json")
HISTORY_FILE = os.path.join(DATA_DIR, "prediction_history.json")

def ensure_data_files():
    """Make sure data directory and files exist."""
    os.makedirs(DATA_DIR, exist_ok=True)
    
    if not os.path.exists(USERS_FILE):
        # Create default admin user
        admin_password = hash_password("admin123")
        default_users = {
            "admin": {
                "user_id": str(uuid.uuid4()),
                "username": "admin",
                "password": admin_password,
                "email": "admin@medipredict.com",
                "full_name": "System Administrator",
                "role": "admin",
                "created_at": datetime.now().isoformat(),
                "age": 30,
                "gender": "Other"
            }
        }
        save_json(USERS_FILE, default_users)
    
    if not os.path.exists(HISTORY_FILE):
        save_json(HISTORY_FILE, [])

def hash_password(password: str) -> str:
    """Hash password using SHA-256."""
    return hashlib.sha256(password.encode()).hexdigest()

def load_json(filepath: str):
    """Load JSON data from file."""
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_json(filepath: str, data):
    """Save data to JSON file."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2, default=str)

def register_user(username: str, password: str, email: str, 
                  full_name: str, age: int, gender: str) -> tuple[bool, str]:
    """
    Register a new user.
    Returns (success: bool, message: str)
    """
    ensure_data_files()
    users = load_json(USERS_FILE)
    
    # Validation
    if not username or len(username) < 3:
        return False, "Username must be at least 3 characters long."
    
    if not password or len(password) < 6:
        return False, "Password must be at least 6 characters long."
    
    if not email or "@" not in email:
        return False, "Please enter a valid email address."
    
    if not full_name:
        return False, "Full name is required."
    
    if username.lower() in [u.lower() for u in users.keys()]:
        return False, f"Username '{username}' already exists. Please choose another."
    
    # Check email uniqueness
    for user_data in users.values():
        if user_data.get("email", "").lower() == email.lower():
            return False, "An account with this email already exists."
    
    # Create new user
    users[username] = {
        "user_id": str(uuid.uuid4()),
        "username": username,
        "password": hash_password(password),
        "email": email,
        "full_name": full_name,
        "role": "user",
        "created_at": datetime.now().isoformat(),
        "age": age,
        "gender": gender
    }
    
    save_json(USERS_FILE, users)
    return True, f"Account created successfully! Welcome, {full_name}!"

def login_user(username: str, password: str) -> tuple[bool, str, dict]:
    """
    Authenticate user login.
    Returns (success: bool, message: str, user_data: dict)
    """
    ensure_data_files()
    users = load_json(USERS_FILE)
    
    if not username or not password:
        return False, "Please enter both username and password.", {}
    
    if username not in users:
        return False, "Invalid username or password.", {}
    
    user = users[username]
    
    if user["password"] != hash_password(password):
        return False, "Invalid username or password.", {}
    
    # Return user data (without password)
    user_data = {k: v for k, v in user.items() if k != "password"}
    return True, f"Welcome back, {user['full_name']}!", user_data

def get_all_users() -> list:
    """Get all users (for admin use)."""
    ensure_data_files()
    users = load_json(USERS_FILE)
    return [
        {k: v for k, v in user.items() if k != "password"}
        for user in users.values()
    ]

def save_prediction(user_id: str, username: str, symptoms: list, predictions: list):
    """Save a prediction to history."""
    ensure_data_files()
    history = load_json(HISTORY_FILE)
    if not isinstance(history, list):
        history = []
    
    record = {
        "record_id": str(uuid.uuid4()),
        "user_id": user_id,
        "username": username,
        "timestamp": datetime.now().isoformat(),
        "symptoms": symptoms,
        "predictions": [
            {
                "disease": p["disease"],
                "confidence": p["confidence"],
                "severity": p["data"]["severity"]
            }
            for p in predictions[:3]
        ],
        "top_prediction": predictions[0]["disease"] if predictions else "No match found"
    }
    
    history.append(record)
    save_json(HISTORY_FILE, history)
    return record["record_id"]

def get_user_history(username: str) -> list:
    """Get prediction history for a specific user."""
    ensure_data_files()
    history = load_json(HISTORY_FILE)
    if not isinstance(history, list):
        return []
    return [r for r in history if r.get("username") == username]

def get_all_history() -> list:
    """Get all prediction history (admin only)."""
    ensure_data_files()
    history = load_json(HISTORY_FILE)
    if not isinstance(history, list):
        return []
    return history

def delete_user_history(username: str):
    """Delete prediction history for a user."""
    ensure_data_files()
    history = load_json(HISTORY_FILE)
    if not isinstance(history, list):
        return
    history = [r for r in history if r.get("username") != username]
    save_json(HISTORY_FILE, history)

def update_user_profile(username: str, updates: dict) -> tuple[bool, str]:
    """Update user profile information."""
    ensure_data_files()
    users = load_json(USERS_FILE)
    
    if username not in users:
        return False, "User not found."
    
    # Fields that can be updated
    allowed_fields = ["email", "full_name", "age", "gender"]
    for field in allowed_fields:
        if field in updates:
            users[username][field] = updates[field]
    
    # Handle password change
    if "new_password" in updates and updates["new_password"]:
        if len(updates["new_password"]) < 6:
            return False, "New password must be at least 6 characters."
        users[username]["password"] = hash_password(updates["new_password"])
    
    save_json(USERS_FILE, users)
    return True, "Profile updated successfully!"