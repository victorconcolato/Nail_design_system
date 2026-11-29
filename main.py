from view.tela_cadastro_clientes import Tela_Cadastro
from view.tela_atendimento import Tela_Atendimento
from view.tela_agendamento import Tela_Agendamento
from view.tela_inicial import Tela_Inicial
from PySide6.QtWidgets import *

class Sistema(QStackedWidget):
    def trocar_tela(self, tela):
        match tela:
            case "inicial": #Se emitirem algum signal dizendo "inicial", FAÇA:
                self.setCurrentIndex(0)
            case "cadastro":#Se emitirem algum signal dizendo "cadastro", FAÇA:
                self.setCurrentIndex(1)
            case "atendimento": #Se emitirem algum sinal dizendo "atendimento", FAÇA:
                self.setCurrentIndex(2)
            case "agendamento": #Se emitirem algum sinal dizendo 'agendamento', FAÇA:
                self.setCurrentIndex(3)    
    
    def __init__(self):
        super().__init__()
        from banco_dados import criar_tabela_clientes
        criar_tabela_clientes()
        self.tela_inicial = Tela_Inicial() #Criando um item QtStackeWidget para adicioná-lo à lista de paginas utilizáveis
        self.addWidget(self.tela_inicial) #Adicionando a tela inicial ao QStackWidget
        
        self.tela_cadastro = Tela_Cadastro()
        self.addWidget(self.tela_cadastro)
        
        self.tela_atendimento = Tela_Atendimento()
        self.addWidget(self.tela_atendimento)

        self.tela_agendamento = Tela_Agendamento()
        self.addWidget(self.tela_agendamento)

        self.tela_inicial.sinal_inicial.connect(self.trocar_tela) #Quando a tela inicial emitir um sinal definido por ela, conecte com a função trocar_tela
        self.tela_cadastro.sinal_cadastro.connect(self.trocar_tela) #Quando a tela cadastro emitir um sinal definido por ela, conecte com a função trocar_tela
        self.tela_atendimento.sinal_atendimento.connect(self.trocar_tela) #Quando a tela atendimento emitir um sinal definido por ela, conecte com a função trocar_tela
        # self.tela_agendamento.sinal_agendamento.connect(self.trocar_tela) #Quando a tela agendamento emitir um sinal definido por ela, conecte com a função trocar tela.

if __name__ == "__main__":
    app = QApplication([])

    sistema = Sistema()

    sistema.show()

    app.exec()