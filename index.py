import biblioteca

#──────────── COMEÇO DO PROGRAMA ───────────────────────#

lista_patrimonio = biblioteca.carregar_dados()
while True:
    linha = "="*30
    print("\n"+ linha)
    print("   REGISTRO DE PATRIMÔNIOS")
    print(linha)
    print("1. Adicionar equipamento.\n2. Ver lista de equipamentos.\n3. Atulizar equipamento." \
        "\n4. Deletar equipamento\n5. Buscar um item.\n0. Sair do programa")
    print(linha + "\n")
    try:
        escolha = int(input("Escolha uma das opções acima: "))
    except ValueError:
        print("[OPÇÃO INVÁLIDA - ERRO DE VALOR] Você precisa informar apenas números inteiros entre os listados no menu (0-5).")
    else:
        match escolha:
            case 1:
                print("Você escolheu adicionar um novo equipamento à lista!\n")
                novo_patrimonio = biblioteca.cadastrar_item(lista_patrimonio)
                if novo_patrimonio is not False:
                    lista_patrimonio.append(novo_patrimonio)
            case 2:
                print("Você escolheu ver a lista de equipamentos!\n")
                biblioteca.listar_itens(lista_patrimonio)
            case 3:
                print("Você escolheu atualizar um equipamento!\n")
                lista_patrimonio = biblioteca.atualizar_item(lista_patrimonio)
            case 4:
                print("Você escolheu remover um equipamento da lista!\n")
                lista_patrimonio = biblioteca.deletar_item(lista_patrimonio)
            case 5:
                print("Você escolheu procurar um equipamento na lista!\n")
                biblioteca.buscar_item(lista_patrimonio)                
            case 0:
                print("Você escolheu encerrar o programa!\nAguarde...")
                break
            case _:
                print("[OPÇÃO INVÁLIDA] Escolha uma das opções dentro do menu.")
biblioteca.salvar_dados(lista_patrimonio)
print("Finalizando...")
print("Programa encerrado e salvo com sucesso!")