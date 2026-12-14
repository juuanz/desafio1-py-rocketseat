contatos= []

def salvar_contato(contatos, nome_contato,telefone):
    contato = {"nome": nome_contato,"telefone": telefone, "ativo": True, "favorito": False}
    if len(telefone) < 11 or len(telefone) > 11:
        print("\nNúmero de telefone maior que o padrão.")
    else:
        contatos.append(contato)
        print(f"\nO contato {nome_contato} foi salvo com sucesso!")
        return

def listar_contatos(contatos):
    print("\nLista de contatos atual")
    for indice,contato in enumerate(contatos, start= 1):
        favorito = "✓" if contato["favorito"] else " "
        nome_contato = contato["nome"]
        print(f"\n{indice}. {nome_contato} - Favorito [{favorito}]")

def editar_contato(contatos, indice_contato, novo_nome_contato):
    indice_contato_ajustado = int(indice_contato) - 1
    if indice_contato_ajustado >= 0 and indice_contato_ajustado < len(contatos):
        contatos[indice_contato_ajustado]["nome"] = novo_nome_contato
        print(f"\nO contato de índice {indice_contato} foi editado para: {novo_nome_contato}")  
    else:
        print("\nO índice do contato não foi encontrado.")
    return    

def deletar_contato(contatos, indice_contato_del):
    indice_contato_del_ajustado = int(indice_contato_del) - 1
    if indice_contato_del_ajustado >= 0 and indice_contato_del_ajustado < len(contatos):
        del contatos[indice_contato_del_ajustado]
    else:
        print("\nO índice do contato não foi encontrado.")
    print("\nContato deletado com sucesso!")
    return

def marcar_contato_favorito(contatos,indice_contato_favorito):
    indice_contato_favorito_ajustado = int(indice_contato_favorito) - 1
    if indice_contato_favorito_ajustado >= 0 and indice_contato_favorito_ajustado < len(contatos):
        contatos[indice_contato_favorito_ajustado]["favorito"] = True
        print("\nO contato foi marcado como favorito! ")
    else:
        print("\nO índice do contato não foi encontrado. ")



while True:
    print("\n===AGENDA DE CONTATOS===")
    print("\n1 - Salvar contato")
    print("\n2 - Editar contato")
    print("\n3 - Deletar contato")
    print("\n4 - Marcar contato como favorito")
    print("\n5 - Listar contatos")
    print("\n6 - Encerrar programa")

    escolha = input("\nDigite o número da ação que deseja executar: ")

    if escolha == "6":
        print("\nPrograma encerrado!")
        break
    elif escolha == "1":
        nome_contato = input("\nDigite o nome do contato a ser salvo: ")
        telefone = input("\nDigite o número do contato com DDD: ")
        salvar_contato(contatos, nome_contato,telefone)
    elif escolha == "2":
        listar_contatos(contatos)
        indice_contato = input("\nDigite o índice do contato que deseja editar: ")
        novo_nome_contato = input("\n Digite o novo nome do contato escolhido: ")
        editar_contato(contatos,indice_contato,novo_nome_contato)
    elif escolha == "3":
        listar_contatos(contatos)
        indice_contato_del = input("\nDigite o índice do contato que deseja deletar: ")
        deletar_contato(contatos, indice_contato_del)
    elif escolha == "4":
        listar_contatos(contatos)
        indice_contato_favorito = input("\nDigite o índice do contato que deseja marcar como favorito: ")
        marcar_contato_favorito(contatos, indice_contato_favorito)
    elif escolha == "5":
        listar_contatos(contatos)


        




