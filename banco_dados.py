def criar_tabela_clientes():
    import sqlite3
    conexao = sqlite3.connect("bd_nail_design.db")
    cursor = conexao.cursor()

    criacao_tabela_clientes = """
    CREATE TABLE IF NOT EXISTS Clientes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    Nome TEXT NOT NULL,
    Endereco TEXT NOT NULL,
    Whatsapp TEXT NOT NULL,
    Alergia TEXT NOT NULL,
    Tipo_unha TEXT,
    Observacoes TEXT)
    """
    cursor.execute(criacao_tabela_clientes) 
    
    conexao.commit()
    cursor.close()
    conexao.close()

def criar_tabela_agendamento():
    import sqlite3
    conexao = sqlite3.connect("bd_nail_design.db")
    cursor = conexao.cursor()

    criacao_bd = """
    CREATE TABLE IF NOT EXISTS Agendamento(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    Nome TEXT NOT NULL,
    Data TEXT NOT NULL,
    Serviço TEXT NOT NULL,
    Observacoes TEXT)
    """

    cursor.execute(criacao_bd)
    conexao.commit()
    cursor.close()
    conexao.close()

def inserir_cadastro_cliente(cliente:dict):
    import sqlite3
    criar_tabela_clientes()
    conexao = sqlite3.connect("bd_nail_design.db")
    cursor = conexao.cursor()
    
    comando_sql = "INSERT INTO Clientes (Nome, Endereco, Whatsapp, Alergia, Tipo_unha, Observacoes) VALUES (?,?,?,?,?,?)"
    cursor.execute(comando_sql, (cliente['Nome'],cliente['Endereço'],cliente['Whatsapp'],cliente['Alergia'],cliente['Tipo de Unha'],cliente['Observações']))
    conexao.commit()
    cursor.close()
    conexao.close()


def consultar_nome_clientes():
    import sqlite3
    conexao = sqlite3.connect("bd_nail_design.db")
    cursor = conexao.cursor()

    comando_sqlite = "SELECT nome FROM Clientes "

    cursor.execute(comando_sqlite)
    consulta = cursor.fetchall()
    cursor.close()
    conexao.close()
    return consulta

def salvar_agendamento(dicionario):
    import sqlite3
    
    conexao = sqlite3.connect("bd_nail_design.db")
    cursor = conexao.cursor()
    
    comando_sqlite = "INSERT INTO Agendamento(Nome, Data, Serviço) VALUES (?,?,?)"

    cursor.execute(comando_sqlite,(dicionario["Nome"],dicionario["Data"],dicionario["Serviço"]))
    conexao.commit()
    cursor.close()
    conexao.close()