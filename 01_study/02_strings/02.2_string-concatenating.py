

################################################
############ STRING CONCATENATING ##############
################################################
my_str_1 = 'hello'
my_str_2 = 'world'
str_plus_str = my_str_1 + ' ' + my_str_2
print(str_plus_str) # hello world

####################################################
####### CONCATENATING STRINGS WITH NUMBERS #########
####################################################
# if you try to concatenate a string with a number, you'll get a TypeError, because python does not automatically convert other data types like integers into strings when you concatenate them.
#### name = 'john doe'
#### age = 26
#### name_age = name + age
#### print(name_age) # you'll can get and erro

#########################################################
############ ASSIGNMENT and CONCATENATION ###############
#########################################################
# You can also use the augmented assignment operator for concatenation. This is represented by a plus and equals sign (+=), and performs both concatenation and assignment in one step:
name = 'John Doe'
age = 26
name_age = name
name_age += str(age) # it's equivalent to: 'name_age = name_age + str(age)'
print(name_age) # John Doe26

# You can also use *= to repeat a string and assign the result back to the same variable:
sound = 'ha'
sound *= 3 # it's equivalent to: 'sound = sound * 3'
print(sound) # hahaha





