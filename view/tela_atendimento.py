from PySide6.QtWidgets import *
from PySide6.QtCore import *
class Tela_Atendimento(QWidget):
    sinal_atendimento = Signal(str) #Inclusão da possibilidade de emissão de sinal
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        self.setLayout(layout)

        #Campo Nome Cliente
        self.label_nome = QLabel("Nome do Cliente")
        self.input_nome = QLineEdit()
        layout.addWidget(self.label_nome)
        layout.addWidget(self.input_nome)

        #Campo Serviço
        self.label_servico = QLabel("Serviço Realizado")
        self.input_servico = QLineEdit()
        layout.addWidget(self.label_servico)
        layout.addWidget(self.input_servico)

        #Campo Forma_Pgto
        self.label_pgto = QLabel("Forma de Pagamento")
        self.input_pgto = QLineEdit()
        layout.addWidget(self.label_pgto)
        layout.addWidget(self.input_pgto)

        #Campo Observação
        self.label_obs = QLabel("Observações")
        self.input_obs = QPlainTextEdit()
        layout.addWidget(self.label_obs)
        layout.addWidget(self.input_obs)


        #Botão Voltar
        self.botao_voltar = QPushButton("Voltar")
        self.botao_voltar.clicked.connect(lambda: self.sinal_atendimento.emit("inicial"))
        layout.addWidget(self.botao_voltar)
        
        #Botão Salvar
        self.botao_salvar = QPushButton("Salvar")
        layout.addWidget(self.botao_salvar)
        self.botao_salvar.clicked.connect(self.salvar)
        

    def salvar(self):
        atendimento = {"Nome": self.input_nome.text(), "Servico": self.input_servico.text(),"Forma de Pagamento": self.input_pgto.text(), "Observações": self.input_obs.toPlainText()}
        print(atendimento)