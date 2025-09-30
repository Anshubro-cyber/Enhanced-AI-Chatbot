print("Hello! I am ChatBot 🤖")

while True: 
    name = input("What's your name? ").strip().capitalize()
    print(f"Nice to meet you, {name}! 😊")

 
    mood = input("How are you feeling today? (good/bad/okay/excited): ").lower().strip()

    if mood == "good":
        print("That's wonderful! Keep shining 😄")
    elif mood == "bad":
        print("I'm sorry to hear that. Remember, tough times don’t last forever 💪")
    elif mood == "okay":
        print("Hmm, sounds like an average day. Let’s make it better! 🌈")
    elif mood == "excited":
        print("Wow! That’s awesome energy! 🎉")
    else:
        print("Thanks for sharing. Every feeling matters. 💙")

    
    topic = input("Do you want to talk about hobbies or food? ").lower().strip()

    if "hobby" in topic:
        hobby = input("Cool! What’s your favorite hobby? ").strip()
        print(f"Nice! {hobby} sounds fun. You should do it more often, {name}! 🎨⚽🎵")
    elif "food" in topic:
        food = input("Yummy! What’s your favorite food? ").strip()
        print(f"Mmm... {food} sounds delicious! 🍕🍔🍩")
    else:
        print("No worries, we can chat about anything next time. 🌟")

   
    again = input("Do you want to chat again? (yes/no): ").lower().strip()
    if again != "yes":
        print(f"It was great talking with you, {name}. Have a fantastic day! 🌟")
        break
