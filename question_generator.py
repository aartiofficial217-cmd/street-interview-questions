import random

questions = [
    "Agar tumhe ek din ke liye invisible hone ki power mil jaye, sabse pehle kya karoge?",
    "Tumhari life ka sabse embarrassing moment kya tha?",
    "Agar phone 7 din ke liye band ho jaye, tum survive kar paoge?",
    "10 lakh mile to sabse pehle kya kharidoge?",
    "Tumhe lagta hai tum kitne percent smart ho?",
    "Agar tumhe apne best friend ko ek word me describe karna pade to kya bologe?",
    "Log tumhe kitne saal ka samajhte hain?",
    "Agar tumhe ek superpower choose karni pade, konsi loge aur kyu?",
    "Chai ya Coffee?",
    "Gaon ya Sheher?",
    "Bike ya Car?",
    "Online shopping ya Market jaake shopping?",
    "Subah jaldi uthna ya Raat bhar jaagna?",
    "Paisa ya Sukoon?",
    "10 second me 5 filmo ke naam batao.",
    "Bina ruke 1 se 20 tak ulta gino.",
    "Apne naam ko ulta bol ke dikhao.",
    "Bina hase 20 second tak camera ki taraf dekho.",
    "Agar tumhe apni life ki ek galti sudharne ka mauka mile, konsi sudharoge?",
    "Tumhare dost tumhe kis naam se bulate hain?",
    "Agar aaj tumhara last day ho, sabse pehle kise call karoge?",
    "Tumne kabhi kisi ko bina bataye uski cheez use ki hai?",
    "School me tumhara sabse funny teacher kon tha?",
    "Agar tumhe ek crore mile lekin phone hamesha ke liye chhodna pade, manoge?",
]

def get_random_question():
    return random.choice(questions)

if __name__ == "__main__":
    print("Street Interview Question Generator")
    print("Enter dabao naya question lene ke liye, band karne ke liye q likho.")
    while True:
        choice = input("\nEnter dabao: ")
        if choice.lower() == "q":
            print("Band ho gaya. Dhanyavaad!")
            break
        print("Question:", get_random_question())
