
import json
from collections import Counter
from statistics import mean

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
                raw_rating = None

        # Validate rating
        if raw_rating not in range(1, 6):
            raw_rating = None

        user["rating"] = raw_rating

        # 2. Handle missing age
        raw_age = user.get("age")

        try:
            age = int(raw_age) if raw_age is not None else None
            if age is not None and age <= 0:
                age = None
        except (ValueError, TypeError):
            age = None

        user["age"] = age

        # 3. Remove duplicate users
        name = str(user.get("name") or "").strip().lower()

        if not name or name in unique_users:
            continue

        unique_users.add(name)

        # 4. Add cleaned user
        cleaned_data.append(user)

    return cleaned_data


# 5. Generate meaningful insights
def generate_insights(data, original_data):

    total = len(data)

    ratings = [
        user["rating"]
        for user in data
        if user["rating"] is not None
    ]

    ages = [
        user["age"]
        for user in data
        if user["age"] is not None
    ]

    # Basic statistics
    average_rating = round(mean(ratings), 2) if ratings else None
    average_age = round(mean(ages), 2) if ages else None

    rating_distribution = Counter(ratings)

    # 6. Generate insights
    insights = []

    if average_rating is not None:
        if average_rating >= 4:
            insights.append(
                "Users are generally highly satisfied."
            )
        elif average_rating >= 3:
            insights.append(
                "User satisfaction is moderate."
            )
        else:
            insights.append(
                "User satisfaction is low and needs improvement."
            )

    if rating_distribution:
        most_common_rating, count = rating_distribution.most_common(1)[0]

        insights.append(
            f"The most common rating is {most_common_rating} "
            f"stars, given by {count} users."
        )

    if average_age is not None:
        insights.append(
            f"The average user age is {average_age} years."
        )

    # 7. Calculate data quality
    missing_age = sum(
        1 for user in data if user["age"] is None
    )

    missing_rating = sum(
        1 for user in data if user["rating"] is None
    )

    duplicate_count = len(original_data) - total

    missing_age_percentage = round(
        missing_age / total * 100, 2
    ) if total else 0

    missing_rating_percentage = round(
        missing_rating / total * 100, 2
    ) if total else 0

    # 8. Generate recommendations
    recommendations = []

    if missing_age:
        recommendations.append(
            "Collect missing age information to improve demographic analysis."
        )

    if missing_rating:
        recommendations.append(
            "Review missing or invalid ratings and request valid feedback."
        )

    if average_rating is not None and average_rating < 3:
        recommendations.append(
            "Investigate user complaints and improve the areas "
            "causing low ratings."
        )

    elif average_rating is not None and average_rating < 4:
        recommendations.append(
            "Analyze neutral feedback and identify opportunities "
            "to improve user satisfaction."
        )

    elif average_rating is not None:
        recommendations.append(
            "Maintain current service quality and identify "
            "features users appreciate."
        )

    if duplicate_count:
        recommendations.append(
            "Check duplicate records to ensure user data remains accurate."
        )

    if not recommendations:
        recommendations.append(
            "Data quality looks good. Continue monitoring new records."
        )

    # 9. Create report
    report = {
        "total_original_records": len(original_data),
        "total_cleaned_records": total,
        "removed_records": duplicate_count,
        "average_rating": average_rating,
        "average_age": average_age,
        "highest_rating": max(ratings) if ratings else None,
        "lowest_rating": min(ratings) if ratings else None,
        "rating_distribution": dict(rating_distribution),
        "missing_age_count": missing_age,
        "missing_age_percentage": missing_age_percentage,
        "missing_rating_count": missing_rating,
        "missing_rating_percentage": missing_rating_percentage,
        "insights": insights,
        "recommendations": recommendations
    }

    return report


# 10. Read original JSON file
with open(
    "practicefolder/store_data.json",
    "r",
    encoding="utf-8"
) as file:
    data = json.load(file)


# 11. Clean data
result = clean_data(data)


# 12. Generate insights and recommendations
report = generate_insights(result, data)


# 13. Save cleaned JSON data
with open(
    "cleaned_data.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(result, file, indent=4, ensure_ascii=False)


# 14. Save insights report
with open(
    "insights_report.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(report, file, indent=4, ensure_ascii=False)


# 15. Display results
print("\n========== DATA CLEANING SUMMARY ==========")

print("Original records:", report["total_original_records"])
print("Cleaned records:", report["total_cleaned_records"])
print("Removed records:", report["removed_records"])

print("\n========== DATA INSIGHTS ==========")

print("Average Rating:", report["average_rating"])
print("Average Age:", report["average_age"])
print("Highest Rating:", report["highest_rating"])
print("Lowest Rating:", report["lowest_rating"])

print("\nRating Distribution:")

for rating, count in report["rating_distribution"].items():
    print(f"{rating} stars: {count} users")

print("\n========== MEANINGFUL INSIGHTS ==========")

for insight in report["insights"]:
    print("-", insight)

print("\n========== RECOMMENDATIONS ==========")

for recommendation in report["recommendations"]:
    print("-", recommendation)

print("\n========== DATA QUALITY ==========")

print("Missing ages:", report["missing_age_count"])
print("Missing ratings:", report["missing_rating_count"])

print("\nGenerated files:")
print("1. cleaned_data.json")
print("2. insights_report.json")

print("\nData cleaning and analysis completed successfully!")
