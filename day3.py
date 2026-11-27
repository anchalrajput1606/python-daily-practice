# find vowels in a word

word = input("enter a word:- ")
word= word.lower()
vovels = "aeiou"
count=0
for char in word:
    if char in vovels:
        count+=1
        print (count)
