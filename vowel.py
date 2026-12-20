word=input("Enter the word :")
length=len(word)
for i in range(0,length):
    if word[i]=='a' or word[i]=='e' or word[i]=='i' or word[i]=='o' or word[i]=='u' or word[i]=='A' or word[i]=='E' or word[i]=='I' or word[i]=='O' or word[i]=='U':
        continue
    else:
        break
if i==length-1:
    print("The word is vowel")
else:
    print("The word is not vowel")
