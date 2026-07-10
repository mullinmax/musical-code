import threading
import time
import random

# He got joo-joo eyeball, he one holy roller...
freaks = ["old flat top", "joo joo eyeball", "monkey finger", "spinal cracker"]

def do_what_he_please(who):
    time.sleep(random.uniform(0.1, 0.5))  # he just do what he please
    print(f"{who}: got to be a joker, he just do what he please")

if __name__ == "__main__":
    me = threading.current_thread()
    band = [threading.Thread(target=do_what_he_please, args=(f,)) for f in freaks]

    for member in band:
        member.start()  # everyone off doing their own thing

    print("Come together...")
    for member in band:
        member.join()   # ...right now
    print(f"...over {me.name}")  # over me
