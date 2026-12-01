from PySide6.QtWidgets import *
from PySide6.QtCore import Signal
class Tela_Cadastro(QWidget):
    sinal_cadastro = Signal(str) #Inclusão da possibilidade de emissão de sinal
    def __init__(self):
        super().__init__()
        #Criação do layout
        layout = QVBoxLayout()

        #Nome da aba da tela
        self.setWindowTitle("Cadastro de Clientes")

        #Criação de widgets
        titulo = QLabel("Cadastro de Novo Cliente")
        layout.addWidget(titulo)

        #Cadastro Nome
        label_nome = QLabel("Nome")
        self.input_nome = QLineEdit(placeholderText="Digite o nome completo")
        layout.addWidget(label_nome)
        layout.addWidget(self.input_nome)

        #Cadastro Endereço
        label_endereco = QLabel("Endereço")
        self.input_endereco = QLineEdit(placeholderText="Digite o endereço completo")
        layout.addWidget(label_endereco)
        layout.addWidget(self.input_endereco)

        #Cadastro Whatsapp
        label_whatsapp = QLabel("Whatsapp")
        self.input_whatsapp = QLineEdit(placeholderText="Digite o whatsapp completo")
        layout.addWidget(label_whatsapp)
        layout.addWidget(self.input_whatsapp)

        #Cadastro Alergia
        label_alergia = QLabel("Alergia")
        self.input_alergia = QLineEdit(placeholderText="Informe se possui alergia")
        layout.addWidget(label_alergia)
        layout.addWidget(self.input_alergia)

        #Cadastro Tipo de Unha
        label_unha = QLabel("Tipo de unha")
        self.input_unha = QLineEdit(placeholderText="Digite tipo de unha")
        layout.addWidget(label_unha)
        layout.addWidget(self.input_unha)

        #Cadastro Observações
        label_obs = QLabel("Observações")
        self.input_obs = QTextEdit(placeholderText="Digite as observações completo")
        layout.addWidget(label_obs)
        layout.addWidget(self.input_obs)

        #Botão voltar
        self.botao_voltar = QPushButton("Voltar")
        self.botao_voltar.clicked.connect(lambda: self.sinal_cadastro.emit("inicial"))#"Quando aperta botão_voltar, emita um signal dizendo "inicial"
        layout.addWidget(self.botao_voltar)

        #Botão salvar
        self.botao_salvar = QPushButton("Salvar")
        layout.addWidget(self.botao_salvar)
        self.botao_salvar.clicked.connect(self.salvar)
        

        #Inclusão do layout na janela
        self.setLayout(layout)


    def limpar_campos(self):
        self.input_nome.clear()
        self.input_endereco.clear()
        self.input_whatsapp.clear()
        self.input_alergia.clear()
        self.input_unha.clear()
        self.input_obs.clear()
    
    def salvar(self):
        import sqlite3
        from banco_dados import inserir_cadastro_cliente
        cliente = {
        'Nome': self.input_nome.text(),
        'Endereço': self.input_endereco.text(),
        'Whatsapp': self.input_whatsapp.text(),
        "Alergia": self.input_alergia.text(),
        "Tipo de Unha": self.input_unha.text(),
        "Observações": self.input_obs.toPlainText()}
        inserir_cadastro_cliente(cliente)
        self.limpar_campos()

