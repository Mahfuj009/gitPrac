
#keyword arguments= proceded by an identifier
# Helps readability
#order of arguments does not matter
# 1.Positional 2. default 3.keyword 4.arbitrary
def hello(greeting , title,first,last):
    print(f"{greeting} {title} {first} {last}")

hello("Hello","Mr","spongebob","squarepants")

hello(title='spongebob',greeting='hello',first='mahfuj',last='ahmed')

for x in range(1,10):
    print(x,end=' ')
print("1","2",'3','4',sep="-")

def get_phone(country,area,first,last):
    return f"{country}-{area}-{first}-{last}"
phone_num=get_phone(country=1,area=123,first=456,last=7890)
print(phone_num)

