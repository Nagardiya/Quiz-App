Z = { 
    'A': "Add Question",
    'B': "Show Question",
    'C': "Start Question",
    'D': "Exit"
}
print(Z)
M_L = []
question = None
answer = None

while True:
    choice = str(input("select one: ")).lower().upper()

    if choice == "A":
        i = int(input("How many questions do you want to add? "))

        for i in range(i):
            question = str(input("Add Question: "))
            answer = str(input("Add Answer: "))
            M_L.append({"question" : question ,"answer": answer})

    # print(M_L)
    elif choice == "B":
        for itmes in M_L:
            print("Questions:" , itmes["question"],"\n" ":", "Answer:", itmes["answer"])
    
    elif choice == "C":
        if not M_L:
            print("No questions available")
        else:
            for item in M_L:
                user_answer = str(input(f"{item['question']} "))
                if user_answer.lower() == item['answer'].lower():
                    print("Correct!")
                else:
                    print("Incorrect!")
    else:
        print("Exit")
        break     
    
# upeercase and lowercase
#     
    
    
    
           





# library book add karvi and serach by name
#book id 
#author Name
#publish date
#book Name
# book show
# add
#search






  