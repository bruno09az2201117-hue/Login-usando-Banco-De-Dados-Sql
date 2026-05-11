import sqlite3

def cadastrar_usuario():
    #Conectar banco de dado
    conexao = sqlite3.connect("usuario.db")
    cursor = conexao.cursor()
    
    #criar as tabela do banco de dados
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuario (
    usuario TEXT,
    senha TEXT,
    gmail TEXT
    )
    """)
    
    usuario = str(input("Digite Seu usuario "))
    gmail = str(input("Digite seu gmail "))
    senha = str(input("Digite sua senha "))
    
    
    cursor.execute("""
    INSERT INTO usuario (usuario, gmail, senha)
    VALUES (?, ?, ?)
    """, (usuario, gmail,senha))
    
    #salva as informação adicionada ou alterada no banco de dados
    conexao.commit()
    #fecha o banco de dados
    conexao.close()

def login():
    #Conecatar ao banco de dados
    conexao = sqlite3.connect("usuario.db")
    #Mexer no banco de dados
    cursor= conexao.cursor()
    
    gmail = str(input("Digite seu gmail "))
    senha = str(input("Digite sua senha "))
    
    #puxar dados do meu banco de dado
    cursor.execute("""
    SELECT * FROM usuario
    WHERE gmail = ? and senha = ?
    """,(gmail, senha))
    
    #vai salvar o resultado da busca
    busca = cursor.fetchone()
    
    
    if busca:
        print("Login Realizado")
    
    else:
        print("Senha ou gmail invalido")
        

def menu():
    
    while True:
        print("_" * 30 , "\n")
        
        #Opção
        print("1 - Registrar Usuario")
        print("2 - Login de Usuario")
        print("3 - Sair")
        
        print("_" * 30 , "\n")
        
        #Escolha
        opcao = str(input("Escolha uma opção: ")).lower().strip()
        
        if opcao in ["1","registrar usuario"]:
            cadastrar_usuario()
        
        elif opcao in ["2","login de usuario"]:
            login()
            break
        else:
            break

menu()