import requests
import random
import html
    




def main():
    url = "https://opentdb.com/api.php?amount=5"
    response = requests.get(url, timeout=10)
    data = response.json()
    total_q = 5    
    awnsd_cor = 0
    awnsd_wrng = 0
    if response.status_code ==  200:
        questions = data["results"]
        for rec in questions:

            print(f"{html.unescape(rec["question"])}")
            answers = [rec["correct_answer"], *rec['incorrect_answers']]
            random.shuffle(answers)
            for idx,ans in enumerate(answers):
                print(f"{idx +1}: {html.unescape(ans)}")
            resp = player_resp(len(answers))
            if answers[resp] == rec["correct_answer"]:
                print("You got it!")
                awnsd_cor = awnsd_cor + 1
            else:
                print(f"Incorrect. The correct answer was {rec["correct_answer"]}")
                awnsd_wrng = awnsd_wrng + 1
    prct_score = (awnsd_cor / total_q) * 100
    print("You just finished the triva!!!")
    print("Amount of questions: 5")
    print(f"Questions awnsered correctly: {awnsd_cor}")
    print(f"Questions awnsered wrong: {awnsd_wrng}")
    print(f"Your precentage score: {prct_score}%")
        

def player_resp(max=4):
    """returns a user input number from 0 to max (exclusive max)"""
    while True:
        try:
            resp = int(input("Enter the number of your awnser: ")) -1
            if 0 <= resp < max:
                break
            else:
                print("Invalid response")
        except ValueError:
            print("That is not a valid awnser please try again.")
    return resp



if __name__ == "__main__":
    main()
    # def display_stats():
    # if awnsd_cor == 5:
    #     print("WOW! Great goob!")
    # elif awnsd_cor == 4:
    #     print("That's pretty good almost 5 out of 5!")
    # elif awnsd_cor == 3:
    #     print("You did alright you are in the middle of the tabble!")
    # elif awnsd_cor == 2 or 1:
    #     print("You got at least 1 right.")
    # else:
    #     print("You really need to hit the books.")