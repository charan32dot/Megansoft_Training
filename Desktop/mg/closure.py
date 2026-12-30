def make_greeter(greeting_word):      # Outer function (packs the lunchbox)
    def say_hi(name):                 # Inner function (carries the lunchbox)
        print(f"{greeting_word}, {name}!")
    return say_hi                     # Returns the inner function
 
morning_hi = make_greeter("Good morning")
evening_hi = make_greeter("Good evening")
 
morning_hi("Prasanna")   # Good morning, Prasanna!
evening_hi("Harshitha")  # Good evening, Harshitha!
has context menu