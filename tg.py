# exercise method .join()
# exercise 01
words = ["I", "love", "Python"]
result = " ".join(words)
print(result)

# exercise 02
numbers = [10, 20, 30, 40, 50]
num = ",".join(map(str,numbers))
print(num)

#exercise 03
sentence = input().split()
words1 = sentence[::-1]
result1 = " ".join(words1)
print(result1)

#exercise 04
words2 = input().split()
space = " ".join(words2)
print(space)

#exercise 05
text = input().split(",")
merge = " | ".join(text)
print(merge)
