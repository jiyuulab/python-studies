

#############################################
############### STRING INDEX ################
#############################################
# - each caracter in a string has a position called an index.
# - index is zero-based
# - to access a character by its index, you use square brackets '[]' with the index of characters you want to access inside
my_str = "Hello-World"
print(my_str[0]) # H
print(my_str[1]) # e
print(my_str[2]) # l
print(my_str[3]) # l
print(my_str[4]) # o
print(my_str[5]) # -
print(my_str[-5]) # W
print(my_str[-4]) # o
print(my_str[-3]) # r
print(my_str[-2]) # l
print(my_str[-1]) # d

#######################################################
################### STRING SLICING ####################
#######################################################
# lets you extract characters from a certain intex to another
#### string[start:stop]
my_str = 'hello world'
print(my_str[1:4]) # ell
print(my_str[:7])  # hello w
print(my_str[6:]) # world
print(my_str[:]) # hello world

#######################################################
############# OPTIONAL "STEP" PARAMETER ###############
#######################################################
# he specify the increment between each index in the slice
#### string[start:stop:step]
print(my_str[0:11:2]) # hlowrd - the slicing starts at index 0, stops before 11, and extracts every second character
print(my_str[::-1]) # dlrow olleh - you can reverse a string with step, in this way

##############################################
########## MUTABLE/IMMUTABLE VALUES ##########
##############################################
# - values can ben mutable and immutable in python
# - mutable values can be changed after it is created, while an immutable values cannot
# - you can point a variable at a new value, which is called 'reassignment', but you can't change an immutable values itself

# strings are immutable in python, but you can still reassign a variable to a different string:
greeting = 'hi'
greeting = 'hello'
print(greeting) # hello

# but direct modification of a string isn't allowed:
#### greeting = 'hi'
#### greeting[0] = 'H'
#### print(greeting)





