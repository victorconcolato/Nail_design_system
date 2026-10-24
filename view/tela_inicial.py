from PySide6.QtWidgets import *


class TelaInicial(QWidget): #Classe criada que é filha de QWidget
    def __init__(self):
        super().__init__() 

        self.setWindowTitle("Sistema Nail Design")  #Cria o titulo da página
        self.resize(800,600)
        layout = QVBoxLayout() #Cria o Layout da página

        #Botões e 'labels' da página:
        
        titulo = QLabel("Sistema Nail Design")
        botao_clientes = QPushButton("Cadastro de Clientes")
        botao_agendamento = QPushButton("Agendamento de Clientes")
        botao_estoque = QPushButton("Controle de Estoque")

        #Layout da página - Colocando os botões dentro de um layout
        layout.addWidget(titulo)
        layout.addWidget(botao_clientes)
        layout.addWidget(botao_agendamento)
        layout.addWidget(botao_estoque)

        #Layout da página - Colocando o layout dentro da página

        self.setLayout(layout)



app = QApplication([])

janela = TelaInicial()
janela.show()
app.exec()