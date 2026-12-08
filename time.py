from time import sleep, time

def count(start, end):


    for x in range(start, end + 1):
        print(x)   
        sleep(1)               # Inside loop
                    # Inside loop

    print("Counting completed!")  # Outside loop


count(1, 5)
