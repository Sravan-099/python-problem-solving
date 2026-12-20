'''
a = "hello sravan "
vowels = ""
consonents = ""
for i in a:
    if i in 'aeiou':
        vowels+= i
    else :
        consonents += i

print("vowels :", vowels)
print("consonents :" , consonents)
 '''
a = "hello sravan "
vowels = 0
consonents = 0
for i in a:
    if i in 'aeiou':
        vowels+= 1
    elif i.isalpha:
        consonents += 1

print("vowels :", vowels)
print("consonents :", consonents)
