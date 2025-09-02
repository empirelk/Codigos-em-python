#codigo clinica medica
#sistema CRUD completo
#definindo listas para armazenamento

medcod = []
mednome = []
medtef = []
medrg = []
medcpf = []
meddata = []

while True:

    print()
    print("clinica medica - gerenciamento")
    print()
    vop = int(input("[1]cadastrar \n[2]alterar \n[3]consultar \n[4]excluir escolha"))

    if (vop == 1): 
        print("cadastro do paciente")
        cod = int(input("codigo: "))
        nom = str(input("nome: "))
        tef = str(input("telefone: "))
        rg = str(input("rg: "))
        cpf = str(input("cpf: "))
        data = str(input("data nascimento: "))

        print()
        vopc = str(input("dados corretos? (s/n?): "))

        if (vopc == "S") or (vopc == "s"):
            medcod.append(cod)
            mednome.append(nom)
            medtef.append(tef)
            medrg.append(rg)
            medcpf.append(cpf)
            meddata.append(data)

            print()
            print("dados cadastrados com sucesso!")

    if (vop == "S") or (vop == "s"):
        print("alterar dados do paciente")
        nom = str(input("nome: "))
        tef = str(input("telefone: "))
        rg = str(input("rg: "))
        cpf = str(input("cpf: "))
        data = str(input("data nascimento: "))

        try:

            cod= int(input("codigo: ")) 
            posicao = medcod.index(cod)

            mednome[posicao] = nom
            medtef[posicao] = tef
            medrg[posicao] = rg
            medcpf[posicao] = cpf
            meddata[posicao] = data

            print()
            print("dados alterados com sucesso!")
        except ValueError:
            print()
            print("codigo nao encontrado!")


    if (vop == 3): 
        print("alterar dados do paciente")

        try:

            cod= int(input("codigo: ")) 
            posicao = medcod.index(cod)

            print()
            print(f"nome: {mednome[posicao]}")
            print(f"contato: {medtef[posicao]}")
            print(f"rg: {medrg[posicao]}")
            print(f"cpf: {medcpf[posicao]}")
            print(f"data de nascimento: {meddata[posicao]}")

            print()
            print("consulta finalizada!") 

        except ValueError:
            print()
            print("codigo nao encontrado!")  

    if (vop == 4): 
        print("alterar dados do paciente")
        cod = int(input("codigo: "))

        nom = str(input("nome: "))
        tef = int(input("telefone: "))
        rg = int(input("rg: "))
        cpf = int(input("cpf: "))
        data = int(input("data nascimento: "))

    try:

        cod= int(input("codigo: ")) 
        posicao = medcod.index(cod)

        print()
        print(f"nome: {mednome[posicao]}")
        print(f"contato: {medtef[posicao]}")
        print(f"rg: {medrg[posicao]}")
        print(f"cpf: {medcpf[posicao]}")
        print(f"data de nascimento: {meddata[posicao]}")

        vop4 = str(input("deseja excluir esse cadastro? (s/n): "))
        if (vop4 == "S") or (vop4 == "s"):
            del medcod[posicao]
            del mednome[posicao]
            del medtef[posicao]
            del medrg[posicao]
            del medcpf[posicao]
            del meddata[posicao]

            print()
            print("dados excluidos com sucesso!")
        print()
        print("consulta finalizada!") 

    except ValueError:
            print()
            print("codigo nao encontrado!")  
            
    
    if (vopc == "S"):
            medcod.append(cod)
            mednome.append(nom)
            medtef.append(tef)
            medrg.append(rg)
            medcpf.append(cpf)
            meddata.append(data)

            print()
            print("dados cadastrados com sucesso!")
                        
