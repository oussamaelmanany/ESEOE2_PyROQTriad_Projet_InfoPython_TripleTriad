#creation et gestion des matrices
tableJeux=[["1","2","3"],["4","5","6"],["7","8","9"]]
mainJoueur_1=["carte1","carte2","carte3","carte4","carte5"]
mainJoueur_2=["carte1","carte2","carte3","carte4","carte5"]
joueurActu=True
#carte_1,carte_2,carte_3,carte_4,carte_5,carte_6,carte_7,carte_8,carte_9,carte_10=""
#listeCartes=[carte_1,carte_2,carte_3,carte_4,carte_5,carte_6,carte_7,carte_8,carte_9,carte_10]

def afficheTable(tableJeux):
    for elem in tableJeux:
        print("[",end=" ")
        for l in elem:
            print(f"{l:15s}",end="")
        print("]",end="\n")

def tour(joueurActu):   #joueur1 = True et joueur2(bot) = False
    if joueurActu:
        joueurActu=False
    else:
        joueurActu=True

    return joueurActu

def caseTable(caseChoisi, caseDjChoisi=[]): #Faut changer x,y en a,b pour éciter les conflit
    verifCase=True
    while verifCase:
        verifCase=False
        for c in caseDjChoisi:
            if caseChoisi==c:
                print(f"La case {caseChoisi} à déja été joué.")
                verifCase=True
                break
        
    caseDjChoisi.append(caseChoisi)
    print(caseDjChoisi)
    if caseChoisi==1:
        a,b=0,0
    elif caseChoisi==2:
        a,b=1,0
    elif caseChoisi==3:
        a,b=2,0
    elif caseChoisi==4:
        a,b=0,1
    elif caseChoisi==5:
        a,b=1,1
    elif caseChoisi==6:
        a,b=2,1
    elif caseChoisi==7:
        a,b=0,2
    elif caseChoisi==8:
        a,b=1,2
    elif caseChoisi==9:
        a,b=2,2
    
    return a,b

def carteJoue():
    carteActu=int(input("Entrer le numero de la carte que vous voulez jouer (1-5)"))
    while carteActu<1 or carteActu>5:
        print(f"la carte {carteActu} n'existe pas. \n")
        carteActu=int(input("Entrer le numero de la carte que vous voulez jouer (1-5)"))
    return carteActu

def distrib(listeCartes): #A faire quand on aura les classes
    pass

def jeux(tableJeux,mainJoueur_1,mainJoueur_2,joueurActu):
    if joueurActu:
            carteActu=carteJoue
            mainJoueur_1[carteActu]
            pass

"""for i in range(5):
    caseChoisi=int(input("choisi case"))
    if joueurActu: joueur="j1"
    elif not joueurActu: joueur="j2"
    y,x=caseTable(caseChoisi,caseDjChoisi=[])
    if joueur=="j1":
        tableJeux[x][y]=f"{mainJoueur_1[carteJoue()-1]} {joueur}"
    else:
        tableJeux[x][y]=f"{mainJoueur_2[carteJoue()-1]} {joueur}"
    joueurActu=tour(joueurActu)
    afficheTable(tableJeux)"""