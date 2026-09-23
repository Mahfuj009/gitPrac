#list comprehension= a concise way to create lists in python
# {expression for value in iterable if condition}
double =[]
for x in range(1,11):
    double.append(x*2)
print(double)

doubles=[y*2 for y in range(20,31)]
print(doubles)

triples=[z*3 for z in range (1,11)]
print(triples)

fruits=["apple","orange","mango","banana"]
fruits=[fruit.upper() for fruit in fruits]
print(fruits)

fruits=[fruit.upper() for fruit in ["apple","orange","mango","banana"]]
print(fruits)

fruits=["apple","orange","mango","banana"]
fruits_char=[fruit[0] for fruit in fruits]
print(fruits_char)

numbers=[1,-2,3,-4,5,-6]
positive_num = [num for num in numbers if num>=0]
print(positive_num)
negative_num= [num for num in numbers if num<0 ]
print(negative_num)
even_nums= [num for num in numbers if num%2==0]
print(even_nums)
odd_nums= [num for num in numbers if num%2==1]
print(odd_nums)
#execise
marks = [85,42,75,90,30]
passing_grades = [grade for grade in marks if grade >=60]
print(passing_grades)


num = [num for num in range(0,10)]
print(num)
even = [num*2 for num in num if num%2 == 0]
print(even)













