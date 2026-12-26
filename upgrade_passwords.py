import sys
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
backend_dir = os.path.join(base_dir, 'backend')
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from werkzeug.security import generate_password_hash, check_password_hash
import db

users = db.query("SELECT id, username, role, password_hash FROM users")
print(f"Total users found: {len(users)}")

updated_count = 0
for u in users:
    p_hash = u['password_hash']
    plain_password = None
    if p_hash.startswith('HASH:'):
        plain_password = p_hash[5:]
    elif p_hash.startswith('scrypt:') or p_hash.startswith('pbkdf2:'):
        # Already hashed
        continue
    else:
        # Might be plain text
        plain_password = p_hash

    if plain_password:
        new_hash = generate_password_hash(plain_password)
        db.execute("UPDATE users SET password_hash = %s WHERE id = %s", (new_hash, u['id']))
        updated_count += 1
        print(f"Updated user ID {u['id']} ({u['username']}) - role: {u['role']}")

print(f"\nSuccessfully hashed passwords for {updated_count} users.")

# Verification
demo_accounts = [
    ('admin', 'Admin@123'),
    ('rohit.mgr', 'Rohit@456'),
    ('priya.mgr', 'Priya@456'),
    ('amit.staff', 'Amit@789'),
    ('sneha.staff', 'Sneha@789'),
    ('rajesh.staff', 'Rajesh@789'),
    ('meena.staff', 'Meena@789')
]

print("\n--- Verifying Demo Accounts ---")
all_ok = True
for username, pwd in demo_accounts:
    user = db.query("SELECT id, username, role, password_hash, is_active FROM users WHERE username = %s", (username,), fetchone=True)
    if not user:
        print(f"FAIL: {username} not found in database!")
        all_ok = False
        continue
    valid = check_password_hash(user['password_hash'], pwd)
    print(f"User: {username:15} | Role: {user['role']:8} | Active: {user['is_active']} | Password Valid: {valid}")
    if not valid:
        all_ok = False

if all_ok:
    print("\nALL DEMO ACCOUNTS VERIFIED AND WORKING!")
else:
    print("\nSOME DEMO ACCOUNTS FAILED VERIFICATION!")
