import requests
import random
url = "https://opentdb.com/api.php?amount=5"
response = requests.get(url, timeout=10)
data = response.json()

if response.status_code ==  200:
    print(f"{data["question"]}")
    print(f"1. {data["correct_answer"]}")
    print(f"2. {data['incorrect_answers'[0]]}")
    print(f"3. {data['incorrect_answers'[1]]}")
    print(f"4. {data['incorrect_answers'[2]]}")