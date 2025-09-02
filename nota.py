#codigo principal


vnome = str(input("Digite nome do aluno: "))
vnota1 = float(input("nota 1 bimestre: "))
vnota2 = float(input("nota 2 bimestre: "))
vnota3 = float (input("nota 3 bimestre: "))
vnota4 = float(input("nota 4 bimestre: "))

vmedia = (vnota1 + vnota2 + vnota3 + vnota4) /4

if (vmedia < 4):
    print(f"o aluno {vnome} tirou media {vmedia} e foi REPROVADO!")
elif (vmedia < 5.5):
          print(f"o aluno {vnome} tirou media {vmedia} e foi para RECUPERAÇÃO!")
elif(vmedia <6.9):
           print(f"o aluno {vnome} tirou media {vmedia} e foi para CONSELHO0!")
else:
        print(f"o aluno {vnome} tirou media {vmedia} e foi APROVADO!")



#
       # if (vmedia < 5):
   # print(f"o aluno {vnome} tirou media {vmedia} e foi REPROVADO!")
#else:
      #  print(f"o aluno {vnome} tirou media {vmedia} e foi APROVADO!")
#