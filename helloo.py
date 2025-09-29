import json
user = {
    "username": "maia123",
    "email": "maia@example.com",
    "password": "securepassword"
}
with open("user_data.json", "w", encoding="utf-8") as file:
    json.dump(user, file)
with open("user_data.json", "r", encoding="utf-8") as file:
    loaded_user = json.load(file)
print(loaded_user)
