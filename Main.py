import sqlite3
from datetime import date


def main():  # Motor principal do app
    mensagem_bemvindo()
    menu_principal()


def mensagem_bemvindo():
    print('Ｖａｍｏｓ ｃｏｍｅçａｒ')


def menu_principal():
    print('1.Crie sua Conta')
    print('2.Acesse seu ambiente de trabalho')
    opcao_selecionada = int(input('Selecione uma opção: '))
    if opcao_selecionada == 1:
        criar_conta()
    elif opcao_selecionada == 2:
        fazer_login()
    else:
        print('Selecione uma função válida!')
        menu_principal()


def conectar_banco():
    conexao = sqlite3.connect("Organiza.sqlite")
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Usuários(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            "Usuário" TEXT NOT NULL,
            "Senha" TEXT NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER NOT NULL,
            titulo TEXT NOT NULL,
            descricao TEXT,
            prioridade TEXT DEFAULT 'media',
            status TEXT DEFAULT 'pendente',
            categoria TEXT,
            data_vencimento TEXT,
            data_criacao TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (usuario_id) REFERENCES Usuários(id)
        )
    """)
    conexao.commit()
    return conexao


def criar_conta():
    print("\n Criar Conta ")
    usuario = input("Digite o nome de usuário: ")
    senha = input("Crie uma senha: ")
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute(
        'INSERT INTO Usuários ("Usuário", "Senha") VALUES (?, ?)',
        (usuario, senha)
    )
    conexao.commit()
    usuario_id = cursor.lastrowid  # pega o ID que acabou de ser criado
    conexao.close()
    print(f"\nConta criada com sucesso, {usuario}!")
    ambiente_trabalho(usuario, usuario_id)


def fazer_login():
    usuario = input("Digite o nome de usuário: ")
    senha = input("Digite sua senha: ")
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute(
        'SELECT id FROM Usuários WHERE "Usuário" = ? AND "Senha" = ?',
        (usuario, senha)
    )
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        usuario_id = resultado[0]
        print(f"\nLogin realizado com sucesso, {usuario}!")
        ambiente_trabalho(usuario, usuario_id)
    else:
        print("\n Usuário ou senha incorretos. Tente Novamente.")
        menu_principal()


def ambiente_trabalho(usuario, usuario_id):
    conexao = conectar_banco()
    cursor = conexao.cursor()
    print(f"\n=== Bem-vindo(a), {usuario}! ===")
    while True:
        print("\n Ambiente de Trabalho ")
        print("1. Cadastrar tarefa")
        print("2. Mostrar tarefas cadastradas")
        print("3. Editar tarefa")
        print("4. Ver tarefas atrasadas")
        print("5. Sair")
        opcao = input("Selecione uma opção: ")

        if opcao == "1":
            cadastro_tarefas(cursor, conexao, usuario_id)
        elif opcao == "2":
            listar_tarefas(cursor, usuario_id)
        elif opcao == "3":
            editar_tarefa_menu(cursor, conexao, usuario_id)
        elif opcao == "4":
            verificar_atrasadas(cursor, usuario_id)
        elif opcao == "5":
            print("Saindo do ambiente de trabalho")
            break
        else:
            print("Selecione uma opcão válida")

    conexao.close()


def cadastro_tarefas(cursor, conn, usuario_id):
    titulo = input("\nDigite o título da tarefa: ")
    descricao = input("Digite uma descrição (ou deixe em branco): ")
    prioridade = input("Prioridade (baixa/media/alta) [padrão: media]: ").lower()
    if prioridade not in ["baixa", "media", "alta"]:
        prioridade = "media"
    categoria = input("Categoria (ou deixe em branco): ")
    data_vencimento = input("Data de vencimento (AAAA-MM-DD, ou deixe em branco): ")

    cursor.execute('''
        INSERT INTO tarefas (usuario_id, titulo, descricao, prioridade, categoria, data_vencimento)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (usuario_id, titulo, descricao or None, prioridade, categoria or None, data_vencimento or None))
    conn.commit()
    print(f"Tarefa '{titulo}' cadastrada com sucesso!")


def listar_tarefas(cursor, usuario_id, ordenar_por="data_vencimento"):
    colunas_validas = ["prioridade", "data_vencimento", "status", "titulo"]
    if ordenar_por not in colunas_validas:
        ordenar_por = "data_vencimento"

    cursor.execute(f'''
        SELECT id, titulo, prioridade, status, categoria, data_vencimento
        FROM tarefas
        WHERE usuario_id = ?
        ORDER BY {ordenar_por}
    ''', (usuario_id,))

    tarefas = cursor.fetchall()
    if not tarefas:
        print("Nenhuma tarefa encontrada.")
        return

    for t in tarefas:
        print(f"[{t[0]}] {t[1]} | Prioridade: {t[2]} | Status: {t[3]} | Categoria: {t[4]} | Vence: {t[5]}")


def editar_tarefa_menu(cursor, conn, usuario_id):
    listar_tarefas(cursor, usuario_id)
    tarefa_id = input("\nDigite o ID da tarefa que deseja editar: ")
    campo = input("Qual campo editar? (titulo/descricao/prioridade/status/categoria/data_vencimento): ").lower()
    novo_valor = input("Novo valor: ")
    editar_tarefa(cursor, conn, tarefa_id, campo, novo_valor)


def editar_tarefa(cursor, conn, tarefa_id, campo, novo_valor):
    campos_validos = ["titulo", "descricao", "prioridade", "status", "categoria", "data_vencimento"]
    if campo not in campos_validos:
        print("Campo inválido.")
        return
    cursor.execute(f"UPDATE tarefas SET {campo} = ? WHERE id = ?", (novo_valor, tarefa_id))
    conn.commit()
    print("Tarefa atualizada!")


def verificar_atrasadas(cursor, usuario_id):
    hoje = date.today().isoformat()
    cursor.execute('''
        SELECT titulo, data_vencimento FROM tarefas
        WHERE usuario_id = ? AND data_vencimento < ? AND status != 'concluida'
    ''', (usuario_id, hoje))
    atrasadas = cursor.fetchall()
    if atrasadas:
        print("⚠️ Tarefas atrasadas:")
        for t in atrasadas:
            print(f" - {t[0]} (venceu em {t[1]})")
    else:
        print("Nenhuma tarefa atrasada.")


if __name__ == '__main__':  # Funcionamento do motor
    main()

# push

