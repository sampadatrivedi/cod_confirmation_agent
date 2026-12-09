import csv

with open("test_messages.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(
            row["message"],
            row["expected_order_status"],
            row["expected_next_step"],
            row["expected_language"],
            sep=" | ",
        )
