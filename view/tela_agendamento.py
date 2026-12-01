from PySide6.QtWidgets import QWidget,QVBoxLayout, QLabel, QDateEdit,QComboBox,QPushButton
from PySide6.QtCore import *
from banco_dados import consultar_nome_clientes, criar_tabela_agendamento, salvar_agendamento
class Tela_Agendamento(QWidget):
    def __init__(self):
        sinal_agendamento = Signal(str) #Inclusão da possibilidade de emissão de sinal
        criar_tabela_agendamento()
        super().__init__()

        layout = QVBoxLayout()
        self.setLayout(layout)

        #Nome Cliente
        self.label_nome = QLabel("Nome do Cliente")
        layout.addWidget(self.label_nome)
        self.input_nome = QComboBox()
        self.input_nome.addItems([item[0] for item in consultar_nome_clientes()])
        layout.addWidget(self.input_nome)
        #Busca no banco de dados uma seleção tipo validação de dados com QComboBox

        #Data de Agendamento
        self.label_data = QLabel("Data de Agendamento")
        layout.addWidget(self.label_data)
        self.input_data =QDateEdit()
        self.input_data.setDate(QDate.currentDate().addDays(1)) #Inicia o texto na data do computador+1
        self.input_data.setMinimumDate(QDate.currentDate()) #Data mínima é a data do computador.
        layout.addWidget(self.input_data)
        #Dia e mês de agendamento por validação de dados com QDateEdit
        
        #Serviço a ser realizado
        self.label_servico = QLabel("Serviço a ser realizado")
        layout.addWidget(self.label_servico)
        self.input_servico = QComboBox()
        self.input_servico.addItems(["Manicure", "Pedicure", "Spa", "Mão e Pé", "Banho de Gel", "Unha de Gel", "Postiça", "Unha de Fibra"])
        layout.addWidget(self.input_servico)

        #Botão Salvar
        self.botao_salvar = QPushButton("Salvar")
        layout.addWidget(self.botao_salvar)
        self.botao_salvar.clicked.connect(self.salvar)
        #Botão Voltar
        self.botao_voltar = QPushButton("Voltar")
        layout.addWidget(self.botao_voltar)
        self.botao_voltar.clicked.connect(lambda: self.sinal_agendamento.emit("inicial"))

    def salvar(self):
        dicionario = {"Nome":self.input_nome.currentText(), "Data": self.input_data.date().toString("dd/MM/yyyy"), "Serviço": self.input_servico.currentText()}
        salvar_agendamento(dicionario)
        print("Agendamento Realizado com sucesso")