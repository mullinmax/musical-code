import threading
import time
import random

def do_what_he_please():
    time.sleep(random.random())

old_flat_top = threading.Thread(target=do_what_he_please)
joo_joo_eyeball = threading.Thread(target=do_what_he_please)
monkey_finger = threading.Thread(target=do_what_he_please)
spinal_cracker = threading.Thread(target=do_what_he_please)

if __name__ == "__main__":
    me = threading.current_thread()
    everybody = [old_flat_top, joo_joo_eyeball, monkey_finger, spinal_cracker]

    for one_and_one_and_one in everybody:
        one_and_one_and_one.start()

    for one_and_one_and_one in everybody:
        one_and_one_and_one.join()  # right now
