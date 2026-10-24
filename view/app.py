from PySide6.QtWidgets import *

def tela_cadastro():
    nova_janela = QWidget() #Cria a nova janela
    nova_janela.show() #Exibe a nova janela

app = QApplication([]) #Cria a aplicação

janela = QWidget() #Cria a janela
janela.setWindowTitle("Sistema Nail Design")#Define o título da janela
janela.resize(800, 600) #Define o tamanho da janela, mas usuário pode redimensionar

layout = QVBoxLayout() #Cria o layout da janela

titulo = QLabel("Sistema Nail Design")
layout.addWidget(titulo) #Adiciona o título ao layout da janela


botao_cadastro_cliente = QPushButton("Cadastrar Cliente") #Cria um botão
botao_estoque = QPushButton("Estoque") #Cria botão Estoque
botao_agendamento = QPushButton("Agendamento") #Cria botão Agendamento

layout.addWidget(botao_cadastro_cliente) #Define a posição do botão na janela pelo layout
layout.addWidget(botao_estoque) #Faz o botão estoque entrar no layout
layout.addWidget(botao_agendamento) #Faz o botão agendamento entrar no layout

botao_cadastro_cliente.clicked.connect(tela_cadastro)
janela.setLayout(layout) #Janela, use este layout para organizar seus componentes

janela.show() #Exibe a janela

app.exec() #Inicia o loop de eventos da aplicação
