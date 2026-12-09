def fizzbuzz_label(n: int) -> list[str]:
    
    if n % 3 == 0 and n % 5 == 0:
        return ["FizzBuzz"]
    elif n % 3 == 0:
        return ["Fizz"]
    elif n % 5 == 0:
        return ["Buzz"]
    else:
        return [str(n)]

def print_separator():
    print("\n" + "―" * 45 + "\n")

def play_fizzbuzz_game():
    print("FizzBuzz Game")
    print("Here are the rules: \n Numbers increase indefinetly! \n If a number can be divided by 3, you say fizz. \n If a number can be divided by 5, you say buzz! \n If a number can be divided by both 3 and 5, you say FizzBuzz. \n Otherwise, just say the number.")
    print("Let's begin!")
    print_separator()

    current_number = 1
    player_turn = True

    while True:
        expected = fizzbuzz_label(current_number)
        if player_turn:
            print(f"Your Turn! Number: {current_number}")
            user_input = input("Your answer: ").strip().lower()
            if user_input in ("q", "quit"):
                print("\nYou quit the game. Thanks for playing!")
                break

            if user_input not in [ans.lower() for ans in expected]:
                print(f"\nOops! Expected one of {expected}, but you said '{user_input}'.")
                print("Machine wins this round!")
                break
            else:
                print("Nice! That’s correct!")
        else:
            print(f"Machine’s turn → Number: {current_number}")
            print(f"Machine says: {expected[0]}")

        player_turn = not player_turn
        current_number += 1
        print_separator()
        if player_turn != True: 
          print(f"  FINAL NUMBER REACHED: {current_number - 1}")
          print("  GAME OVER — THANKS FOR PLAYING! \n")

print(play_fizzbuzz_game())