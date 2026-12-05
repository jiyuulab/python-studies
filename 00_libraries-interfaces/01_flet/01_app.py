import webbrowser
import flet as ft


def main(page: ft.Page):
    page.title = "Treino de Strings - Flet"

    entrada = ft.TextField(label="Digite uma frase ou palavra")
    resultado = ft.Text(value="O resultado vai aparecer aqui")

    def aplicar_upper(e):
        texto = entrada.value or ""
        resultado.value = texto.upper()
        page.update()

    def aplicar_lower(e):
        texto = entrada.value or ""
        resultado.value = texto.lower()
        page.update()

    def aplicar_split(e):
        texto = entrada.value or ""
        resultado.value = str(texto.split())
        page.update()

    def abrir_docs(e):
        webbrowser.open("https://flet.dev/docs/")

    btn_upper = ft.Button(content=ft.Text("MAIUSCULO (.upper)"), on_click=aplicar_upper)
    btn_lower = ft.Button(content=ft.Text("minusculo (.lower)"), on_click=aplicar_lower)
    btn_split = ft.Button(content=ft.Text("Dividir (.split)"), on_click=aplicar_split)
    link_docs = ft.Button(content=ft.Text("Abrir documentacao do Flet"), on_click=abrir_docs)

    page.add(
        entrada,
        btn_upper,
        btn_lower,
        btn_split,
        resultado,
        link_docs,
    )


porta = 8550
url = f"http://127.0.0.1:{porta}"
print(f"A iniciar o Flet em {url} (porta {porta}) ...", flush=True)
ft.run(main, port=porta)
