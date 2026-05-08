import time
import string
import random
otp=string.ascii_letters+string.digits
password=""
for i in range(6):
    password+=random.choice(otp)
print("your verification code is",password)
p=input("Enter your code to continue:")
for i in range(10):
    print(".",end="",flush=True)
    time.sleep(0.5)
print()
if p==password:
    print("Verification completed")
else:
    print("Verification failed")