print("=====WELCOME TO KBC=====")
print("Get ready to play!")
print("Let's start the game")
print("You will be asked 5 questions")
score = 0
questions = []
first_question = "What is the capital of France?"
options_first_question = ["A. Paris", "B. London", "C. Berlin", "D. Madrid"]
questions.append((first_question, options_first_question))
print(first_question)
for option in options_first_question:
    print(option)
answer = input("Enter your answer (A, B, C, or D): ")  
if(answer == "A"):
     print("correct answer")
     score += 1
else:
     print("Incorrect answer. The correct answer is A. Paris")
print("Your score is:", score) 

second_question = "What is the largest planet in our solar system?"
options_second_question = ["A. Earth", "B. Jupiter", "C. Saturn", "D. Mars"]
questions.append((second_question, options_second_question)) 
print(second_question)
for option in options_second_question:
    print(option)
answer = input("Enter your answer (A, B, C, or D): ")      
if(answer == "B"):
     print("correct answer")
     score += 1
else:
      print("Incorrect answer. The correct answer is B. Jupiter")
print("Your score is:", score)

third_question = "which language is primarly used for AIML "
options_third_question = ["A.HTML","B.CSS","C.python","D.XML"]
questions.append((third_question, options_third_question))
print(third_question)
for option in options_third_question:
    print(option)
answer = input("Enter your answer (A, B, C, or D): ")      
if(answer == "C"):
     print("correct answer")
     score += 1
else:
     print("Incorrect answer. The correct answer is C.python")  
print("your score is:",score)   

fourth_question = "which planet is known as red planet "
options_fourth_question = ["A.venus","B.mars","C.jupiter","D.mercury"]
questions.append((fourth_question, options_fourth_question))
print(fourth_question)
for option in options_fourth_question:
    print(option)
answer = input("Enter your answer (A, B, C, or D): ")      
if(answer == "B"):
     print("correct answer")
     score += 1
else:
     print("Incorrect answer. The correct answer is B.mars")  
print("your score is:",score) 

fifth_question = "which is the national animal of india?"
options_fifth_question = ["A.lion","B.tiger","C.elephant","D.peacock"]
questions.append((fifth_question, options_fifth_question))
print(fifth_question)
for option in options_fifth_question:
     print(option)
answer = input("enter your answer (A, B, C, or D ): ")     
if(answer == "B"):
     print("correct answer")
     score += 1
else:
     print("incorrect answer .the correct answer is B.tiger")
print("your score is:",score)     
print("GAMEOVER!")
print("final score:",score) 
if score == 5:
     print("excellent you are the winner") 
elif score == 4:
     print("very good") 
elif score == 3:
     print("good try")
else:
     print("better luck next time")