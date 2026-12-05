

#########################################
############## DATA TYPES ###############
#########################################
# 'texto', "texto"   #string
# 10, -28            #integer / número inteiro
# 10.5, -5           #float / número com ponto flutuante
# True, False        #boolean

print('')
print('########################################')
print('########## VERIFICADOR DE TIPOS ########')
print('########################################')

texto = 'isso é um texto'
numero = 31
flutuante = 15.74
boleano = True





#########################################
##### VERIFICANDO TIPOS DOS VALORES #####
#########################################
# type() - mostra/exibe o tipo do valor
print('')
print(type(texto,))
print(type(numero))
print(type(flutuante))
print(type(boleano))

# isinstance() - verifica se o valor é de determinado tipo e devolve um valor booleano (True/False)
print('')
print(isinstance(texto, str))
print(isinstance(numero, int))
print(isinstance(flutuante, float))
print(isinstance(boleano, bool))
print(isinstance(flutuante, (str, int))) #se o valor for de 1 dos tipos entre parenteses, isinstance vai retornar TRUE. nesse caso, flutuante é boolean, então retorna FALSE




