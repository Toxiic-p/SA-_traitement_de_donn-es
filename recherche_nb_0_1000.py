def deviner_nb():
    min=0
    max=1000
    c=0
    rep=""
    print("Choisissez un nombre entre 0 et 1000 inclus. Je vais essayer de le deviner.")
    print("Je vais proposer un nombre.")
    print("	S'il est plus grand, tapez sur '+'")
    print("	S'il est plus petit, tapez sur '-'")
    print("	Si c'est votre nombre, tapez sur '='")
    input("Appuyer sur Entrée lorsque vous avez choisi un nombre : ")
    input("----------- Appuyer sur Entrée pour démarrer ----------- ")
    while not rep=="=":
        mil=int((max+min)/2)
        if min==max:
            print("Erreur, arrêt du programme.")
            break
        if rep=="+":
            min=mil+1
        elif rep=="-":
            max=mil-1
        else:
            c-=1
            print("Mauvais choix de caractère, réessayez.")
        c+=1
        mil=int((max+min)/2)
        print("Je propose : ", mil)
        rep=str(input("Votre réponse : "))
    print("Votre nombre est : ", mil)
    print("Nombre de tentatives : ",c)
deviner_nb()