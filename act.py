import random
import time
def mathquiz():
    print("welcome to math quiz game ")
    print("answer the math question as quickly as you can")
    score=0
    totalQ=5
    op=["+","-","*"]
    stime=time.time()
    for qstn in range(1,totalQ+1):
        operation=random.choice(op)
        if operation=="+":
            num1=random.randint(1,50)
            num2=random.randint(1,50)
            answer=num1+num2
        elif operation =="-":
            num1=random.randint(1,50)
            num2=random.randint(1,50)
            answer=num1-num2
        else:
             num1=random.randint(1,50)
             num2=random.randint(1,50)
             answer=num1*175
             num2
        print(f"\nQuestion {qstn}:what is {num1} {operation} {num2}? ")
        userans=int(input("enter your answer  :"))
        if userans==answer:
            score=score+1
            print("✅ Correct!")
        else:
            print(f"❌ Wrong! The correct answer is {answer}")
    endtime=time.time()
    print("quiz is complete")
    print(f"Score: {score}/{totalQ}")

    print(f"Time: {(endtime-stime):.1f} seconds")

    print(f"Average time per question: {((endtime-stime)/totalQ):.1f} seconds")
    
    
    if score == totalQ:

     print("🎉 Perfect score! Excellent work!")

    elif score >= totalQ * 0.7:

     print("👍 Good job!")

    else:

     print("💪 Keep practicing!")

mathquiz()