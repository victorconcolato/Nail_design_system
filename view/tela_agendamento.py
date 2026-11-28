from PySide6.QtWidgets import QWidget,QVBoxLayout, QLabel
from PySide6.QtCore import *
class Tela_Agendamento(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()
        self.setLayout(layout)

        #Nome Cliente
        self.label_nome = QLabel("Nome do Cliente")
        #Busca no banco de dados uma seleção tipo validação de dados com QComboBox

        #Data de Agendamento
        self.label_data = QLabel("Data de Agendamento")
        #Dia e mês de agendamento por validação de dados com QDateEdit
        
        #Serviço a ser realizado
        self.label_servico = QLabel("Serviço a ser realizado")
        #Validação de Dados com serviços que possam ser prestados com QComboBox



