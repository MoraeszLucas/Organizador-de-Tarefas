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
        input('Crie um nome de usuário')
        int(input('Crie uma senha'))
    elif opcao_selecionada == 2:
        input('Insira seu nome de usuário')
        int(input('Insira a sua senha'))
    else:
        print('Selecione uma função válida!')

if __name__ == '__main__': #Funcionamento do motor
    main()

#Pull