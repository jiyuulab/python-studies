

###############################################
################## STRINGS ####################
###############################################
# strings podem ser declaradas com aspas duplas, simples e 3 aspas duplas/simples para strings multilinhas
name2 = 'example' #aspas simples

name3 = "example" #aspas duplas

name4 = '''this is
a multiline
string (simple quotes)''' #três aspas simples

name5 = """this is
a multiline
string (double quotes)""" #três aspas duplas

print(name4, '\n')
print(name5, '\n')





###########################################
##### DIFFERENTS WAYS OF WRITE QUOTES #####
###########################################
msg = "it's a sunny day"
msg = "it\'s a sunny day"
msg = "here is a 'single' quote"
msg = 'here is a "double" quote'
msg = "here is a \"double\" quote!"
msg = 'here is a \'single\' quote'





##########################################
############ ESCAPE SEQUENCES ############
##########################################
# \n - newline
# \t - tab
# \\ - single backslash
print('this is\na new line', '\n')
print('this is a \ttab', '\n')
print('this is a backslash C:\\Home\\Daru\\', '\n')





#############################################
############## OPERATOR `in` ################
#############################################
# may occur that you need to check if a string contains one more characters. you can do this with the operator `in` which returns a boolean value
my_str = 'Hello world'
print('Hello' in my_str) # True
print('hey' in my_str)   # False
print('hi' in my_str)    # False
print('e' in my_str)     # True
print('f' in my_str)     # False
print('')





##############################################
############## `len()` FUNCTION ##############
##############################################
# you can too let a lenght of a string and work with the individual characters in a string (a process called 'indexing') with a function `len()`
my_str = 'hello world'
print(len(my_str)) # 11





#####################################################
################## str() FUNCTION ###################
#####################################################
# python requires all elements to be strings before it can concatenate them (python only concatenate STRINGS), to fix that, you can convert the number into a string with the `str()` function
name = 'john doe '
age = 26
name_age = name + str(age)
print(name_age)





#################################################
############### REPEATING STRINGS ###############
#################################################
# you can repeat a string by mutiplying it with an integer value by using the `*` operator.
sound = 'ha '
sound = sound * 20 # sound *= 20
print(sound)





########################################################
################# STRING INTERPOLATION #################
########################################################
# The process of inserting variables and expressions into a string is called string interpolation. Python has a category of string called f-strings (short for formatted string literals), which allows you to handle interpolation with a compact and readable syntax.
# F-strings start with f (either lowercase or uppercase) before the quotes, and allow you to embed variables or expressions inside replacement fields indicated by curly braces ({}). Here's an example:
name = 'John Doe'
age = 26
name_age = f'My name is {name} and I am {age} years old'
print(name_age)

num1 = 5
num2 = 10
print(f'The sum of {num1} and {num2} is {num1 + num2}')

# Note how you don't need to convert non-string types with the str() function. In the example above, the value of the age, num1, and num2 variables is converted under the hood into a string during the interpolation process.





