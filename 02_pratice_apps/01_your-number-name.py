
myNumber = input('type your name!\n')
print(myNumber)

x = 0
y = 1
countNumber = 0
while x < len(myNumber):
  countNumber += ord(myNumber[x:y])
  print(myNumber[x:y], '- ',
        ord(myNumber[x:y]), '- ',
        countNumber
        )
  x += 1
  y += 1

print('your number name is: ', countNumber)

