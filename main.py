import wikipedia as wp
import warnings

def get_random_page(triesleft=3):
    if triesleft > 0:
        try:
            print("Fetching page..")
            page = wp.page(wp.random())
            return page
        except Exception as e:
            #print(f"An exception occurred: {e}")
            print(f"An exception occurred, retrying..")
            return get_random_page(triesleft-1)
    else:
        return None

def do_turn(hint):
    win = 0
    print("\nFetching random pages (please wait)...")
    pages = [get_random_page() for _ in range(2)]
    if None not in pages:
        words = list(map(lambda x:len(x.content.split(" ")),pages))
        print("\nGuess which page contains the most words:")
        print(f"1 - '{pages[0].title}'\n{pages[0].content[:hint]}...\n\nOR\n2 - '{pages[1].title}'\n{pages[1].content[:hint]}...")
        guess = "0"
        while guess.strip() not in ["1","2"]:
            guess = input("Guess 1 or 2!\n>>")
        if words[int(guess)-1] == max(words):
            print("You guessed correct!!")
            win = 1
        else:
            print("You guessed wrong!!")
            win = 0
        print(f"1 - {words[0]} words in '{pages[0].title}'"
              f"\n2 - {words[1]} words in '{pages[1].title}'")
        return win
    else:
        print("Could not fetch pages after 3 tries, try again later")
        return None

score = 0
turns = 0
hint = 80
print("\nWIKIPEDIA GAME")
print("Please be patient, the API is very slow!")
while True:
    try:
        turns += 1
        with warnings.catch_warnings(action="ignore"):
            point = do_turn(hint)
        if point is None:
            break
        else:
            score += point
        print(f"\nYou have a score of {score}/{turns}")
        input("(press enter to continue)")
        print("-------------------------------")
    except KeyboardInterrupt:
        break