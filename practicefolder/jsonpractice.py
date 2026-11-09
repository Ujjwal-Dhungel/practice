
import json

def clean_data(data):
    text_to_num = {
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5
    }

    cleaned_data = []
    unique_users = set()

    for user in data:

        # 1. Clean ratings
        raw_rating = str(user.get("rating", "")).strip().lower()

        if raw_rating in text_to_num:
            raw_rating = text_to_num[raw_rating]
        else:
            try:
                raw_rating = int(raw_rating)
            except (ValueError, TypeError):
                pass

        user["rating"] = raw_rating

        # 2. Handle missing age
        raw_age = user.get("age")

        if raw_age is None:
            user["age"] = None

        # 3. Remove duplicate users
        name = user.get("name", "").strip().lower()

        if not name or name in unique_users:
            continue

        unique_users.add(name)

        # 4. Add cleaned user
        cleaned_data.append(user)

    return cleaned_data


# 5. Read original JSON file
with open("practicefolder/store_data.json", "r", encoding="utf-8") as file:
    data = json.load(file)


# 6. Clean the data
result = clean_data(data)


# 7. Automatically generate cleaned JSON file
with open("cleaned_data.json", "w", encoding="utf-8") as file:
    json.dump(result, file, indent=4, ensure_ascii=False)


print("Data cleaning completed successfully!")
print("Total original records:", len(data))
print("Total cleaned records:", len(result))
print("Generated file: cleaned_data.json")
