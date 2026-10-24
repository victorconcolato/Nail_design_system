class Cliente:
    def __init__(self, nome, endereço, whatsapp, alergia, tipo_de_unha, observacoes=None):
        self.nome = nome
        self.endereço = endereço
        self.whatsapp = whatsapp
        self.alergia = alergia
        self.tipo_de_unha = tipo_de_unha
        self.observacoes = observacoes
