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
            print(f"{l:10s}",end="")
        print("]",end="\n")

def tour(joueurActu):   #joueur1 = True et joueur2(bot) = False
    if joueurActu:
        joueurActu=False
    else:
        joueurActu=True

    return joueurActu

def caseTable(caseDjChoisi=[]):
    verifCase=True
    while verifCase:
        caseChoisi=int(input("Entrer la case que vous voulez jouer (0-8)"))
        verifCase=False
        for c in caseDjChoisi:
            if caseChoisi==c:
                print(f"La case {caseChoisi} à déja été joué.")
                verifCase=True
                break
        
    caseDjChoisi.append(caseChoisi)
    print(caseDjChoisi)
    if caseChoisi==1:
        x,y=0,0
    elif caseChoisi==2:
        x,y=1,0
    elif caseChoisi==3:
        x,y=2,0
    elif caseChoisi==4:
        x,y=0,1
    elif caseChoisi==5:
        x,y=1,1
    elif caseChoisi==6:
        x,y=2,1
    elif caseChoisi==7:
        x,y=0,2
    elif caseChoisi==8:
        x,y=1,2
    elif caseChoisi==9:
        x,y=2,2
    
    return x,y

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

for i in range(5):
    a=carteJoue()
    y,x=caseTable()
    tableJeux[x][y]=f"carte {a}"
    afficheTable(tableJeux)