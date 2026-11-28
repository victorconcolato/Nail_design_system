from PySide6.QtWidgets import *
from PySide6.QtCore import *

class Tela_Inicial(QWidget): #Classe criada que é filha de QWidget
    sinal_inicial = Signal(str) #Inclusão da possibilidade de emissão de sinal

    def __init__(self):        
        super().__init__() 
        self.setWindowTitle("Sistema Nail Design")  #Cria o titulo da página
        self.resize(800,600) #Ajusta o tamanho da página
        layout = QVBoxLayout() #Organiza o Layout da página

        #Botões e 'labels' da página:
        
        titulo = QLabel("Sistema Nail Design")
        
        botao_clientes = QPushButton("Cadastro de Clientes")
        botao_clientes.clicked.connect(lambda: self.sinal_inicial.emit("cadastro"))#Quando alguém chamar esta função, emita 'cadastro'.

        botao_atendimento = QPushButton("Atendimentos Realizados")
        botao_atendimento.clicked.connect(lambda: self.sinal_inicial.emit("atendimento"))#Quando alguém chamar esta função, emita 'agendamento'.
        
        botao_agendamento = QPushButton("Agendamento de Clientes")
        botao_agendamento.clicked.connect(lambda: self.sinal_inicial.emit("agendamento"))#Quando alguém chamar esta função, emita 'agendamento'.
        
        botao_estoque = QPushButton("Controle de Estoque")
        botao_estoque.clicked.connect(lambda: self.sinal_inicial.emit("estoque"))#Quando alguém chamar esta função, emita 'estoque'.
        #Layout da página - Colocando os botões dentro de um layout
        layout.addWidget(titulo)
        layout.addWidget(botao_clientes)
        layout.addWidget(botao_atendimento)
        layout.addWidget(botao_agendamento)
        layout.addWidget(botao_estoque)

        #Layout da página - Colocando o layout dentro da página

        self.setLayout(layout)