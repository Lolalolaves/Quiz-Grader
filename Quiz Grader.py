quiz_data = {
    "Which planet is known as the 'Red Planet'?":{
        "Options" : ["A. Venus", "B. Mars", "C. Jupiter", "D. Saturn"],
        "Answer" : "B"
    },
    "What is the largest internal organ in the human body?":{
        "Options" : ["A. Brain", "B. Heart", "C. Lungs", "D. Liver"],
        "Answer" : "D"
    },
    "Who formulated the equation E=mc²?":{
        "Options" : ["A. Isaac Newton", "B. Galileo Galilei", "C. Albert Einstein", "D. Marie Curie"],
        "Answer" : "C"
    },
    "What is the longest river on Earth?":{
        "Options" : ["A. The Amazon River", "B. The Nile River", "C. The Yangtze River", "D. The MIssissippi River"],
        "Answer" : "B"
    },
    "In what city is Leonardo da Vinci's 'The Last Supper' located?":{
        "Options" : ["A. Rome", "B. Florence", "C. Venice", "D. Milan"],
        "Answer" : "D"
    },
    "Which gas do plants take in for photosynthesis?":{
        "Options" : ["A. Oxygen", "B. Nitrogen", "C. Carbon Dioxide", "D. Hydrogen"],
        "Answer" : "C"
    },
    "What is the capital city of Australia?":{
        "Options" : ["A. Sydney", "B. Melbourne", "C. Canberra", "D. Brisbane"],
        "Answer" : "C"
    },
    "Which of the following is the largest planet in our Solar System?":{
        "Options" : ["A. Earth", "B. Jupiter", "C. Neptune", "D. Saturn"],
        "Answer" : "B"
    },
    "Which month is the longest day of the year in the Earth's northern hemisphere?":{
        "Options" : ["A. June", "B. July", "C. August", "D. May"],
        "Answer" : "A"
    },
    "What is the scientific term for a person who studies the stars and planets?":{
        "Options" : ["A. Biologist", "B. Geologist", "C. Astronomer", "D. Chemist"],
        "Answer" : "C"
    }
}

def run_quiz(questions):
    score = 0
    wrong_answers = []
    question_count = 0
    valid_options = ["A","B","C","D"]
    for questions, details in quiz_data.items():
        print(questions)
        question_count += 1
        for option in details ["Options"]:
            print(option)
        user_input = input("Please choose the most appropriate answer : ").upper()
        while user_input not in valid_options :
            user_input = input("Input not valid, please choose another answer: ").upper()
        if user_input == details ["Answer"]:
            print(f"Correct!")
            score += 1
        else :
            print("You answered incorrectly.")
        if user_input != details ["Answer"]:
            incorrect_answers = {
                "Question": questions,
                "User Answer": user_input,
                "Correct Answer": details["Answer"]
            }
            wrong_answers.append(incorrect_answers)   
    final_results = {
        "Final score": score,
        "Total Questions": question_count,
        "Wrong Answers": wrong_answers
    }
    return final_results
    

result = run_quiz(quiz_data)

for key,value in result.items() :
    print (key, value)

            
        
    
        
            
