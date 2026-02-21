print("hello i am ai bot what is your name")
name = input()

print(f"not nice to meet you {name}")

print("How are you feeling today i dont really care but whatever (good/bad)")
mood = input().lower()

if mood == "good":
    print("im glad to hear that")
elif mood == "bad":
    print("womp womp womp not my problem")
else:
    print("um according to my data i cannot answer that...")


hobby = input("what is your favorite hobby? ")
print("bruhhhh that is soooooooo boring try something better")

print(f"it was not nice chatting with you {name}")


rating = input("how many stars would you give your experience? (1-5) ")

if rating.isdigit() and 1 <= int(rating) <= 5:
    print("thanks for your rating")
else:
    print("that is not a valid rating")