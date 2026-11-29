from PySide6.QtWidgets import QWidget,QVBoxLayout, QLabel, QDateEdit, QLineEdit, QTextEdit
from PySide6.QtCore import *
class Tela_Agendamento(QWidget):
    def __init__(self):
        sinal_agendamento = Signal(str) #Inclusão da possibilidade de emissão de sinal
        super().__init__()

        layout = QVBoxLayout()
        self.setLayout(layout)

        #Nome Cliente
        self.label_nome = QLabel("Nome do Cliente")
        layout.addWidget(self.label_nome)
        self.input_nome = QLineEdit()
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
        self.input_servico = QTextEdit()
        layout.addWidget(self.label_servico)
        layout.addWidget(self.input_servico)
        #Validação de Dados com serviços que possam ser prestados com QComboBox
        
