#Arquivo para salvar as funções
import json
arq_db = "patrimonio.json"

def carregar_dados (): #Função que carrega os dados do arquivo   
    try:
        with open(arq_db,'r', encoding='utf-8') as arq:
            lista_dados = json.load(arq)

            if type(lista_dados) is dict:
                lista_dados = [lista_dados]
                print("Arquivo convertido.")
                print("Abrindo lista de equipamentos...")
            elif type(lista_dados) is not list:
                lista_dados = []
                print("Lista vazia criada")
            else:
                print("Arquivo iniciando sem alterações")
                print("Abrindo lista de equipamentos...")
    except (FileNotFoundError, json.JSONDecodeError):
        lista_dados = []
        print("Lista vazia criada")
    finally:
        print("Lista carregada com sucesso!")
    return lista_dados

def cadastrar_item(lista_dados): #Função que cria novos itens a lista de patrimonios
    novo_patrimonio = True
    ano_atual = 2026
    id_eqp = 1
    ptr = input("Informe o patrimônio do equipamento a ser cadastrado: ").strip()
    if not ptr.isdigit():
        print("[ERRO DE VALOR] Você precisa informar apenas números inteiros.")
        return False
    for elem in lista_dados:
        if ptr == elem['patrimonio']:
            novo_patrimonio = False
            id_eqp = elem['id_equipamento']
            break
    if novo_patrimonio == False:
        print(f"Patrimonio informado ja cadastro no ID: {id_eqp}")
        return False
    else:
        eqp = input("Informe o nome do equipamento a ser cadastrado (Ex. monitor, teclado, gabinete, etc...): ").strip().lower()
        sto = input("Informe o setor do equipamento a ser cadastrado: ").strip().lower()
        while True:
            try:
                a_a = int(input("Informe o ano de aquisição do equipamento a ser cadastrado: ").strip())
                if a_a > ano_atual or a_a < 1900:
                    print("Informe um ano com no máximo 4 caracteres. Entre 1900 e 2026.")
                    continue   
            except ValueError:
                print("Informe apenas números inteiros.\n")
            else:
                break
        id_eqp = mapear_id(lista_dados)

        produto = {'id_equipamento': id_eqp, 'equipamento': eqp, 'patrimonio': ptr, 'setor': sto, 'ano_aquisicao': a_a}
        return produto

def mapear_id (lista_dados): #Função que mapea os ID's
    id_lista = []
    id_eqp = 1

    if lista_dados:
        for elem in lista_dados:
            id_lista.append(elem['id_equipamento'])
        id_eqp = max(id_lista) + 1
    return id_eqp

def listar_itens(lista_dados): #Função que exibe a lista de equipamentos cadastrados
    linha = "─" * 38
    print(linha)
    print(" LISTA DE REGISTROS DE PATRIMÔNIOS:\n")
    if lista_dados:   
        for e, elem in enumerate(lista_dados):
            print(f"Equipamento {e+1}:")
            print(f"ID equipamento: {elem['id_equipamento']}")
            print(f"Tipo de Equipamento: {elem['equipamento']}")
            print(f"Patrimônio: {elem['patrimonio']}")
            print(f"Setor: {elem['setor']}")
            print(f"Ano de aquisição: {elem['ano_aquisicao']}")
            if e+1 < len(lista_dados):
                print()
    else:
        print("Lista vazia.")
    print(linha)

def atualizar_item(lista_dados): #Função que atualiza os dados de um equipamento na lista
    listar_itens(lista_dados)
    if lista_dados:
        renovar = ""
        try:
            id_atualizar = int(input("Informe o ID do equipamento que deseja alterar na lista: ").strip())
        except ValueError:
            print("[ERRO DE VALOR] Você precisa informar apenas números inteiros.")
        except IndexError:
            print("[ERRO DE INDEX] O ID informado não existe na lista.")
        else:
            for elem in lista_dados:
                if id_atualizar == elem['id_equipamento']:
                    print(f"Equipamento com ID {id_atualizar} encontrado!")

                    while renovar != "2" and renovar != "nao":
                        print("\nInforme qual dado do equipamento desaja alterar:\n1. Tipo de Equipamento\n" \
                        "2. Patrimônio\n3. Setor\n4. Ano de aquisição")
                        try:
                            opcao = int(input("Escolha uma opção: ").strip())
                        except ValueError:
                            print("[ERRO DE VALOR] Você precisa informar apenas números inteiros.")
                        else:
                            match opcao:
                                case 1:
                                    novo_equipamento = input("Informe o novo tipo de equipamento: ").strip()
                                    elem['equipamento'] = novo_equipamento
                                    print("Tipo de equipamento atualizado com sucesso!")
                                case 2:
                                    cadastrado = False
                                    novo_patrimonio = input("Informe o novo patrimônio: ").strip()
                                    for e in lista_dados:
                                        if novo_patrimonio == e['patrimonio']:
                                            print(f"Patrimônio informado ja cadastro no ID: {e['id_equipamento']}")
                                            cadastrado = True
                                            break
                                    if not cadastrado:
                                        elem['patrimonio'] = novo_patrimonio
                                        print("Patrimônio atualizado com sucesso!")
                                case 3:
                                    novo_setor = input("Informe o novo setor: ").strip()
                                    elem['setor'] = novo_setor
                                    print("Setor atualizado com sucesso!")
                                case 4:
                                    try:
                                        novo_ano_aquisicao = int(input("Informe o novo ano de aquisição (YYYY): ").strip())
                                        if len(str(novo_ano_aquisicao)) != 4:
                                            raise ZeroDivisionError
                                    except ZeroDivisionError:
                                        print("[ERRO DE FORMATO] Você precisa informar um ano com 4 dígitos.")
                                        continue
                                    except ValueError:
                                        print("[ERRO DE VALOR] Você precisa informar apenas números inteiros.")
                                        continue
                                    else:
                                        elem['ano_aquisicao'] = novo_ano_aquisicao
                                        print("Ano de aquisição atualizado com sucesso!")
                                case _:
                                    print("[OPÇÃO INVÁLIDA] Escolha uma das opções dentro do menu.")
                            while True:
                                print("\nDeseja alterar mais algum dado do equipamento?\n1. Sim\n2. Não")
                                renovar = input("Escolha uma opção: ").lower().replace("ã", "a").strip()
                                if renovar == "1" or renovar == "sim":
                                    break
                                elif renovar == "2" or renovar == "nao":
                                    print("Alterações finalizadas com sucesso!")
                                    break
                                else:
                                    print("[OPÇÃO INVÁLIDA] Escolha uma das opções dentro do menu.")
        return lista_dados
    else:
        print("Não há equipamentos para atualizar.")
        return lista_dados

def deletar_item(lista_dados): #Função que deleta um equipamento da lista
    listar_itens(lista_dados)
    if lista_dados:
        try:
            id_deletar = int(input("Informe o ID do equipamento que deseja deletar da lista: ").strip())
        except ValueError:
            print("[ERRO DE VALOR] Você precisa informar apenas números inteiros.")
        except IndexError:
            print("[ERRO DE INDEX] O ID informado não existe na lista.")
        else:
            for elem in lista_dados:
                if id_deletar == elem['id_equipamento']:
                    lista_dados.remove(elem)
                    print(f"Equipamento com ID {id_deletar} deletado com sucesso!")
                    break
        finally:
            print("Operação de deletação finalizada. [RECOMENDADOS VERIFICAR A LISTA].")
        return lista_dados
    else:
        print("Não há equipamentos para deletar.")
        return lista_dados

def exibir_menu_busca(elem):
    print(f"ID equipamento: {elem['id_equipamento']}")
    print(f"Tipo de Equipamento: {elem['equipamento']}")
    print(f"Patrimônio: {elem['patrimonio']}")
    print(f"Setor: {elem['setor']}")
    print(f"Ano de aquisição: {elem['ano_aquisicao']}")

def buscar_item(lista_dados): #Função que busca um equipamento na lista
    if lista_dados:
        busca = False
        print("Essa função serve para buscar um equipamento na lista de patrimonios cadastrados.")
        print("Escolha qual das opções deseja buscar:\n1. ID do equipamento\n2. Tipo de equipamento\n" \
        "3. Patrimônio\n4. Setor\n5. Ano de aquisição")
        escolha = int(input("Escolha uma opção: ").strip())
        match escolha:
            case 1:
                try:
                    id_buscar = int(input("Informe o ID do equipamento que deseja buscar: ").strip())
                except ValueError:
                    print("[ERRO DE VALOR] Você precisa informar apenas números inteiros.")
                else:
                    for elem in lista_dados:
                        if id_buscar == elem['id_equipamento']:
                            print(f"Equipamento com ID {id_buscar} encontrado!\n")
                            exibir_menu_busca(elem)
                            busca = True
                            break
                    if not busca:
                        print(f"Equipamento com ID {id_buscar} não encontrado.\n")

            case 2:
                tipo_buscar = input("Informe o tipo de equipamento que deseja buscar: ").lower().replace("ã", "a").replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ô", "o").replace("õ", "o").replace("ú", "u").strip()
                for elem in lista_dados:
                    if tipo_buscar == elem['equipamento'].lower().replace("ã", "a").replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ô", "o").replace("õ", "o").replace("ú", "u").strip():
                        print(f"Equipamento do tipo {tipo_buscar} encontrado!\n")
                        exibir_menu_busca(elem)
                        busca = True
                if not busca:
                    print(f"Equipamento do tipo {tipo_buscar} não encontrado.\n")
                    
            case 3:
                patrimonio_buscar = input("Informe o patrimônio do equipamento que deseja buscar: ").strip()
                for elem in lista_dados:
                    if patrimonio_buscar == elem['patrimonio']:
                        print(f"Equipamento com patrimônio {patrimonio_buscar} encontrado!\n")
                        exibir_menu_busca(elem)
                        busca = True
                        break
                if not busca:
                    print(f"Equipamento com patrimônio {patrimonio_buscar} não encontrado.\n")
                    
            case 4:
                setor_buscar = input("Informe o setor do equipamento que deseja buscar: ").lower().replace("ã", "a").replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ô", "o").replace("õ", "o").replace("ú", "u").strip()
                for elem in lista_dados:
                    if setor_buscar == elem['setor'].lower().replace("ã", "a").replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ô", "o").replace("õ", "o").replace("ú", "u").strip():
                        print(f"Equipamento do setor {setor_buscar} encontrado!\n")
                        exibir_menu_busca(elem)
                        busca = True
                if not busca:
                    print(f"Equipamento do setor {setor_buscar} não encontrado.\n")

            case 5:
                try:
                    ano_buscar = int(input("Informe o ano de aquisição do equipamento que deseja buscar: ").strip())
                except ValueError:
                    print("[ERRO DE VALOR] Você precisa informar apenas números inteiros.")
                else:
                    for elem in lista_dados:
                        if ano_buscar == elem['ano_aquisicao']:
                            print(f"Equipamento do ano {ano_buscar} encontrado!\n")
                            exibir_menu_busca(elem)
                            busca = True
                    if not busca:
                        print(f"Equipamento do ano {ano_buscar} não encontrado.\n")
            case _:
                print("[OPÇÃO INVÁLIDA] Escolha uma das opções dentro do menu.")         
    else:
        print("Não há equipamentos para buscar.")

def salvar_dados(lista_dados): #Função que salva os dados no arquivo
    try:
        with open(arq_db,'w', encoding='utf-8') as arq:
            json.dump(lista_dados, arq, indent=4, ensure_ascii=False)
        print("Lista de equipamentos salva com sucesso!\n")
    except OSError as e:
        print(f"[ERRO] Não foi possível salvar a lista de equipamentos. Erro: {e}")