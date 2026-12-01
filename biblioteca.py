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
    id_lista = []
    id_eqp = 1

    ptr = input("Informe o patrimônio do equipamento a ser cadastrado: ")
    for elem in lista_dados:
        if ptr in elem['patrimonio']:
            novo_patrimonio = False
            id_eqp = elem['id_equipamento']
            break
            
    if novo_patrimonio == False:
        print(f"Patrimonio informado ja cadastro no ID: {id_eqp}")
        return None
    else:
        eqp = input("Informe o nome do equipamento a ser cadastrado (Ex. monitor, teclado, gabinete, etc...): ")
        sto = input("Informe o setor do equipamento a ser cadastrado: ") 
        a_a = input("Informe o ano de aquisição do equipamento a ser cadastrado: ")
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