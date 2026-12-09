#_________________________Init______________________________
import matrice_Romain as mat
import MatriceGraphique as graph
import pygame
pygame.init()
pygame.display.set_caption("Ma fenêtre")
fenetre=pygame.display.set_mode((800,500))
police = pygame.font.SysFont("arial", 32)
horloge=pygame.time.Clock()
running=True

tableJeux=[["1","2","3"],["4","5","6"],["7","8","9"]]
mainJoueur_1=["carte1","carte2","carte3","carte4","carte5"]
mainJoueur_2=["carte1","carte2","carte3","carte4","carte5"]
joueurActu=True


#_________________________Boucle______________________________
while running:
    graph.graphTable()
    pygame.display.flip()
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
        if event.type==pygame.MOUSEBUTTONUP:
            x,y=event.pos

            caseChoisi=graph.getCase(x,y)
            print(caseChoisi)

            a,b=mat.caseTable(caseChoisi, caseDjChoisi=[])
            if joueurActu:
                tableJeux[a][b]=f"{mainJoueur_1[graph.getCarte(x,y)]} j1"
            else:
                tableJeux[a][b]=f"{mainJoueur_2[graph.getCarte]} j2"
            joueurActu=mat.tour(joueurActu)
            mat.afficheTable(tableJeux)


    horloge.tick(60)