import os
import json  # Error: unused import

# Error: line too long
def process_user(user_id, user_name, user_email, user_phone, user_address, user_country):
    return f"Processing {user_id} {user_name} {user_email} {user_phone} {user_address} {user_country}"


# Error: off-by-one in loop
items = [1, 2, 3, 4, 5]

for i in range(len(items) + 1):
    print(items[i])


# Error: unvalidated input (security)
user_id = input("Enter user ID: ")
query = f"SELECT * FROM users WHERE id = {user_id}"

print(query)