from getpass import getpass
import psycopg
from app.repositories import staff as staff_repo
from app.repositories import users as user_repo
from app.security import hash_password

employee_id = input("Employee_id: ")

role = input("Role (ADMIN, OFFICER, EXECUTIVE): ")

password = getpass("Password: ")

if role not in ("ADMIN", "OFFICER", "EXECUTIVE"):
    raise SystemExit("Unknown role.")

if len(password) < 8:
    raise SystemExit("Password must have at least 8 characters.")

staff = staff_repo.get_staff_by_employee_id(employee_id)

if staff is None:
    raise SystemExit("Staff not found.")


user_data = {
    "staff_id": staff["id"],
    "password_hash": hash_password(password),
    "role": role,
}


try:

    user = user_repo.insert_user(user_data)

except psycopg.errors.UniqueViolation:
    raise SystemExit("This staff member already has an account.")

print("Account created: ", user)



