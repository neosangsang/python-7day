

# if 6 ==5:
#     print("6 is greater than 5")
#     print("1111 ")

# print("2222")

# a = 10
# b=8
# c=11

# if a==10 and b==8:
#     print("true")

# if not a==11:
#     print("false")

# if a==10:
#     print("a is 10")
# elif a==11 :
#     print("a is 11")
# else :
#     print("a is not 10")

# while a<10:
#     print(a)
#     a+=1

# while a<20:
#     print(a)
#     a+=1

# x=[1,2,3,4,5,6,7,8,9,10]
# for i in x:
#     print(i, i*2)

# a="hello world"
# for character in a:
#     if character == "o":
#        print(character)
#     else:
#         print("pass")

# b={'korea': 'seoul', 'usa': 'washington', 'china': 'beijing'}
# for k in b:
#     print(k, b[k])
# b={'korea': 'seoul', 'usa': 'washington', 'china': 'beijing'}

# for v in b.values():
#     print(v, b[v])


# a=[1,2,3,4,5,6,7,8,9,10]
# len(a)
# print(len(a))

# print(sum(a))

# def add(a,b,c=5):
#     sum =a+b+c
#     return sum

# print(add(5,6,10))

# # lambda function
# add=lambda a,b:a+b
# print(add(5,6))

# multi=lambda a,b:a*b
# print(multi(5,6))

strings =["apple","banana","cherry","date"]
strings.sort(key=lambda x: x.lower())

print(strings)