
import sys
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QLineEdit,
    QComboBox,
    QPushButton,
    QMessageBox,
)


class FormularioApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cadastro Simples - PySide6")
        self.resize(380, 220)

        # Layout principal
        layout_principal = QVBoxLayout()

        # Layout do formulário
        form_layout = QFormLayout()

        self.input_nome = QLineEdit()
        self.input_nome.setPlaceholderText("Digite seu nome completo")

        self.input_email = QLineEdit()
        self.input_email.setPlaceholderText("exemplo@email.com")

        self.combo_perfil = QComboBox()
        self.combo_perfil.addItems(["Usuário", "Administrador", "Convidado"])

        form_layout.addRow("Nome:", self.input_nome)
        form_layout.addRow("E-mail:", self.input_email)
        form_layout.addRow("Perfil:", self.combo_perfil)

        # Layout dos botões
        botoes_layout = QHBoxLayout()

        self.btn_limpar = QPushButton("Limpar")
        self.btn_salvar = QPushButton("Salvar")

        # Conectando os cliques dos botões às funções
        self.btn_limpar.clicked.connect(self.limpar_campos)
        self.btn_salvar.clicked.connect(self.salvar_dados)

        botoes_layout.addWidget(self.btn_limpar)
        botoes_layout.addWidget(self.btn_salvar)

        # Adicionando os sub-layouts ao layout principal
        layout_principal.addLayout(form_layout)
        layout_principal.addLayout(botoes_layout)

        self.setLayout(layout_principal)

    def limpar_campos(self):
        self.input_nome.clear()
        self.input_email.clear()
        self.combo_perfil.setCurrentIndex(0)
        self.input_nome.setFocus()

    def salvar_dados(self):
        nome = self.input_nome.text().strip()
        email = self.input_email.text().strip()
        perfil = self.combo_perfil.currentText()

        if not nome or not email:
            QMessageBox.warning(self, "Atenção", "Preencha nome e e-mail antes de salvar.")
            return

        QMessageBox.information(
            self,
            "Dados Salvos",
            f"Cadastro realizado com sucesso!\n\nNome: {nome}\nE-mail: {email}\nPerfil: {perfil}",
        )
        self.limpar_campos()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = FormularioApp()
    janela.show()
    sys.exit(app.exec())


