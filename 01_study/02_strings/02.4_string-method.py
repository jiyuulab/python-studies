

print('\n')
print('#############################################')
print('############### STRING METHODS ##############')
print('#############################################')
#######################################################
################### STRING METHODS ####################
#######################################################
# a method is a function that you call on a value
# to call a string method, write the string/variable followed by a dot and the method call "my_str.upper()"
my_str = "hashida itaru"
print(my_str, "- without method")
print(my_str.upper(), "- with 'upper()' method")

#######################################################
################## ALL METHODS LIST ###################
#######################################################
print('\n')
print('################# upper()################')
# upper() - retorna uma nova string com todos os caracteres em MAIÚSCULO
my_string = "hashida itaru"
print(my_string.upper()) # HASHIDA ITARU

print('################# lower() ###############')
# lower() - retorna uma nova string com todos os caracteres em minúsculo
my_string = "HASHIDA ITARU"
print(my_string.lower()) # hashida itaru





print('\n')
print('################ isupper() ################')
# isupper() - retorna 'True' se a string contiver pelo menos 1 caractere e este for maiúsculo ou se todos os caracteres são maiúsculos. senão, retorna 'False'.
print('PYTHON'.isupper()) # True
print('PYTHON 3!'.isupper()) # True
print('PYTHOn'.isupper()) # False
print('123 !@#'.isupper()) # False
print(''.isupper()) # False
print(' '.isupper()) # False
print('P 123'.isupper()) # True

print('################ islower() ###############')
# islower() - retorna 'True' se a string contiver pelo menos 1 caractere e este for minúsculo ou se todos os caracteres são minúsculos. senão, retorna 'False'.
my_string = 'hashida itaru'
print('python'.islower()) # True
print('python 3!'.islower()) # True
print('pythoN'.islower()) # False
print('123 !@#'.islower()) # False
print(''.islower()) # False
print(' '.islower()) # False
print('p 123'.islower()) # True





print('\n')
print('################ capitalize() ###############')
# capitalize() - retorna uma nova string com a primeira letra maiúscula e as demais minúscula
my_string = 'hashida itaru'
print(my_string.capitalize()) # Hashida itaru

print('################## title() ##################')
# title() - retorna uma nova string com a primeira letra de cada palavra em maiúscula e as demais em minúsculas.
my_string = 'hashida itaru'
print(my_string.title()) # Hashida Itaru





print('\n')
print('############ startswith() #############')
# startswith(prefix) - retorna um valor booleano indicando se uma string começa com o prefixo especificado
my_string = 'hashida itaru'
print(my_string.startswith('hashida')) # True
print(my_string.startswith('hashi')) # True
print(my_string.startswith('ha')) # True
print(my_string.startswith('shida')) # False

print('############# endswith() ##############')
# endswith(suffix) - retorna um valor booleano indicando se uma string termina com o sufixo especificado
my_string = 'hashida itaru'
print(my_string.endswith('itaru')) # True
print(my_string.endswith('aru')) # True
print(my_string.endswith('ru')) # True
print(my_string.endswith('ita')) #False





print('\n')
print('############### split() ###############')
# split(separator) - divide uma string em uma lista de strings com base em um separador específicado. uma lista agrupa valores entre colchetes. se nenhum separador for especificado, 'split()' sepada por espaços em branco.
my_string = 'hashida itaru'
print(my_string.split()) # ['hashida', 'itaru]
my_string = 'hashida-itaru-daru'
print(my_string.split('-')) # ['hashida', 'itaru', 'daru']

print('################ join() #################')
# join() - une as strings de uma coleção em uma única string com um separador
my_string = ['hashida', 'itaru', 'daru-kun']
separator_join = '&' # separador que vai ficar entre as strings
print(separator_join.join(my_string)) #hashida&itaru&daru-kun
print(' '.join(my_string)) # hashida itaru daru-kun
print('-'.join(my_string)) # hashida-itaru-daru-kun





print('\n')
print('################ strip() ################')
# strip() - retorna uma nova string com os caracteres iniciais e finais especificados removidos. se nenhum argumento for passado, remove os espaços em branco inciais e finais.
my_string = 'hashida hashida'
print(my_string.strip('hada')) # shida hashi

print('\n')
print('################ replace() ################')
# replace(old, new) - retorna uma nova string com todas as ocorrências de 'old' substituídas por 'new'.
my_string = 'hashida daru'
print(my_string.replace('daru', 'itaru(new)')) # hashida itaru

print('\n')
print('############## find(substring) ###############')
# find(substring) - retorna o índice da primeira ocorrência da 'substring', ou -1 se não encontrar nenhuma.
my_string = 'hashida itaru'
print(my_string.find('n')) # -1 (n não existe na string)
print(my_string.find('')) # 0
print(my_string.find(' ')) # 7
print(my_string.find('itaru')) # 8 (retorna o indice de 'i')
print(my_string.find('taru')) # 9
print(my_string.find('aru')) # 10
print(my_string.find('ru')) # 11
print(my_string.find('u')) # 12

print('\n')
print('############## count(substring) ##############')
# count(substring) - retorna o número de ocorrências não sobrepostas de uma substring em uma string
my_string = 'hashida itaru'
print(my_string.count('a')) # 3
print(my_string.count('i')) # 2
print(my_string.count('h')) # 2





