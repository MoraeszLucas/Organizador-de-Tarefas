import sqlite3
def main(): #Motor principal do app
    mensagem_bemvindo()
    menu_principal()


def mensagem_bemvindo():
    print('Ｖａｍｏｓ ｃｏｍｅçａｒ')

def menu_principal():
    print('1.Crie sua Conta')
    print('2.Acesse seu ambiente de trabalho')
    opcao_selecionada = int(input('Selecione uma opção'))
    if opcao_selecionada == 1:
        criar_conta()
    elif opcao_selecionada == 2:
        fazer_login()
    else:
        print('Selecione uma função válida!')
        menu_principal()

def conectar_banco():
    conexao = sqlite3.connect('Organizador.sqlite')
    return conexao

def criar_conta():
    print("\n Criar Conta ")
    usuario = input("Digite o nome de usuário: ")
    senha = input("Crie uma senha: ")
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute(
        'INSERT INTO usuario ("Usuário", "Senha") VALUES (?, ?)',
        (usuario, senha)
    )
    conexao.commit()
    conexao.close()
    print(f"\nConta criada com sucesso, {usuario}!")
    ambiente_trabalho(usuario)

def fazer_login():
    usuario = input("Digite o nome de usuário: ")
    senha = input("Digite sua senha: ")
    print(f"\nLogin realizado com sucesso, {usuario}!")
    ambiente_trabalho(usuario)

def ambiente_trabalho(usuario):
    tarefas = []
    print(f"\n=== Bem-vindo(a), {usuario}! ===")
    while True:
        print("\n Ambiente de Trabalho ")
        print("1. Cadastrar tarefa")
        print("2. Mostrar tarefas cadastradas")
        print("3. Sair")
        opcao = input("Selecione uma opção: ")

        if opcao == "1":
            cadastro_tarefas(tarefas)
        elif opcao == "2":
            mostrar_tarefas(tarefas)
        elif opcao == "3":
            print("Saindo do ambiente de trabalho")
            break
        else:
            print("Selecione uma opcão válida")


def cadastro_tarefas(tarefas):
    nova_tarefa = input("\nDigite a tarefa que deseja cadastrar")
    tarefas.append(nova_tarefa)
    print(f"Tarefa '{nova_tarefa}' cadastrada com sucesso!")

def mostrar_tarefas(tarefas):
    print("\n Suas tarefas")
    if not tarefas:
        print("Nenhuma tarefa encontrada")
    else:
        for i, tarefa in enumerate(tarefas, start=1):
            print(f"{i}. {tarefa}")

if __name__ == '__main__': #Funcionamento do motor
    main()

#push

