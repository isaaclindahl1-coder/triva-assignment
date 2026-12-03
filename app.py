import requests
import random
import html

url = "https://opentdb.com/api.php?amount=5"
response = requests.get(url, timeout=10)
data = response.json()

if response.status_code ==  200:
    questions = data["results"]
    for rec in questions:

        print(f"{html.unescape(rec["question"])}")
        answers = [rec["correct_answer"], *rec['incorrect_answers']]
        random.shuffle(answers)
        for idx,ans in enumerate(answers):
            print(f"{idx +1}: {html.unescape(ans)}")
        # resp = int
        # try ValueError:
        #     resp = input("Enter the number of you awnser")    
        # except:
        #     print("That is not a valid awnser please try again.")



        # if resp == int == False:
        #     print("That is not a valid awnser please try again.")
        # else:
        #     pass

def player_resp(resp):
    try:
        resp = int(input("Enter the number of your awnser: ")) -1

    except ValueError:
        print("That is not a valid awnser please try again.")

    if answers[resp] == rec["correct_answer"]:
        print("You got it!")
    else:
        print(f"Incorrect. The correct answer was {rec["correct_answer"]}")
