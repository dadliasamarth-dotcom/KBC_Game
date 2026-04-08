Qustion1 = "What is the capital of India?"
Opstions1 = ["A. Mumbai","B. Delhi","C. Kolkata","D. Chennai"]
Answer1 = "B"

Qustion2 = "Which language is used for web development?"
Opstions2 = ["A. Python","B. HTML","C. C++","D. Java"]
Answer2 = "B"

Qustion3 = "Who is known as the Father of Computers?"
Opstions3 = ["A. Charles Babbage","B. Alan Turing","C. Bill Gates","D. Steve Jobs"]
Answer3 = "A"

Qustion4 = "Which keyword is used to create a function in Python?"
Opstions4 = ["A. function","B. define","C. def","D. fun"]
Answer4 = "C"

Qustion5 = "Which data type is immutable in Python?"
Opstions5 = ["A. List","B. Dictionary","C. Tuple","D. Set"]
Answer5 = "C"

Q1 = [Qustion1,Opstions1,Answer1,10000]
Q2 = [Qustion2,Opstions2,Answer2,20000]
Q3 = [Qustion3,Opstions3,Answer3,30000]
Q4 = [Qustion4,Opstions4,Answer4,40000]
Q5 = [Qustion5,Opstions5,Answer5,50000]

Main = [Q1,Q2,Q3,Q4,Q5]

Total_money = 0

for index, i in enumerate(Main, start=1):
    print("-------------------------------------------------")
    print(f"\nQustion {index}: {i[0]}")

    for opstion in i[1]:
        print(opstion)
    print("-------------------------------------------------")

    user = input("Enter your choice: ").strip().upper()
    if user == i[2]:
        print(f"✅ Answer is correct! You Won ₹{i[3]}")
        Total_money += i[3]
        print("-------------------------------------------------")
    else:
        print("❌ Worng Answer - Game Over")
        break
print("\n💰 Your Total Money",Total_money)