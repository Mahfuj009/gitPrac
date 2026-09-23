#string indexing [start:end:step]
credit_number = "345789-44533"

print(credit_number[4:])

print(credit_number[0])
print(credit_number[0:4])

print(credit_number[:4])
print(credit_number[3:9])

print(credit_number[-1])
print(credit_number[-4:]) #last 4 digits

credit_number= credit_number[::-1] #reverse
print(credit_number)