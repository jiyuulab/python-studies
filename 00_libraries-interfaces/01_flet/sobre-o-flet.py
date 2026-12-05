

import os      # Permite ler e definir variáveis de ambiente do sistema/processo
import socket  # Permite testar e reservar portas de rede locais
import flet as ft  # Biblioteca usada para construir a interface e rodar o app





def achar_porta_livre(host="127.0.0.1", porta_preferida=8080):
  # Cria um socket TCP/IP (AF_INET = IPv4, SOCK_STREAM = TCP) e fecha sozinho ao sair do bloco
  with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    try:
      # Tenta "reservar" a porta preferida no endereço indicado
      s.bind((host, porta_preferida))
      return porta_preferida  # Se deu certo, a porta está livre
    except OSError:
      # Se a porta preferida estiver ocupada, passa 0 para o sistema escolher uma porta livre qualquer
      s.bind((host, 0))
      # getsockname()[1] retorna o número da porta que o sistema atribuiu
      return s.getsockname()[1]







HOST = "127.0.0.1"  # Endereço local (loopback: aponta apenas para o próprio dispositivo)
PORTA = achar_porta_livre(HOST, 8080)  # Obtém 8080 ou outra porta livre
URL = f"http://{HOST}:{PORTA}/"  # Monta o endereço completo para acessar no navegador

# Define variáveis de ambiente caso o servidor interno do Flet consulte alguma delas
os.environ["PORT"] = str(PORTA)
os.environ["FLET_SERVER_PORT"] = str(PORTA)
os.environ["FLET_SERVER_IP"] = HOST

# Imprime a URL na saída e usa flush=True para aparecer logo no terminal
print(f"URL: {URL}", flush=True)






def main(page: ft.Page):
  page.title = "App Local"  # Define o título exibido na aba/janela do app
  page.add(ft.Text(f"Rodando em: {URL}"))  # Adiciona um texto na tela mostrando a URL usada








# Tenta iniciar passando view e port; se a versão do ft.run não aceitar esses argumentos,
# cai para opções mais simples para evitar TypeError
try:
  ft.run(main, view=ft.AppView.WEB_BROWSER, port=PORTA)
except TypeError:
  try:
    ft.run(main, view=ft.AppView.WEB_BROWSER)
  except TypeError:
    ft.run(main)




