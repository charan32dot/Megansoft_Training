def greet():

    print("Hello, team!")
 
# The wrapper (decorator)

def add_banner(original_func):

    def wrapper():

        print("***** START *****")

        original_func()          # Runs greet()

        print("***** END *****")

    return wrapper
 
# Manually wrap greet

greet = add_banner(greet)

greet()
 