import pygame
pygame.init()
pygame.display.set_caption("Ma fenêtre")
fenetre=pygame.display.set_mode((800,500))
police = pygame.font.SysFont("arial", 32)
horloge=pygame.time.Clock()
running=True

def graphTable():
    #centre:    pygame.draw.circle(fenetre, (255, 0, 0), (400, 250), 3)
    #Table de jeux graphique:
    #Lignes
    pygame.draw.line(fenetre, (255, 255, 255), (250, 50), (250, 350), 2)
    pygame.draw.line(fenetre, (255, 255, 255), (350, 50), (350, 350), 2)
    pygame.draw.line(fenetre, (255, 255, 255), (450, 50), (450, 350), 2)
    pygame.draw.line(fenetre, (255, 255, 255), (550, 50), (550, 350), 2)
    #Colonnes
    pygame.draw.line(fenetre, (255, 255, 255), (250, 50), (550, 50), 2)
    pygame.draw.line(fenetre, (255, 255, 255), (250, 150), (550, 150), 2)
    pygame.draw.line(fenetre, (255, 255, 255), (250, 250), (550, 250), 2)
    pygame.draw.line(fenetre, (255, 255, 255), (250, 350), (550, 350), 2)
    #Main du joueur1 (droite)
    pygame.draw.line(fenetre, (255,255,255), (575,50), (575,450), 2)
    pygame.draw.line(fenetre, (255,255,255), (750,50), (750,450), 2)
    pygame.draw.line(fenetre, (255,255,255), (575,50), (750,50), 2)
    pygame.draw.line(fenetre, (255,255,255), (575,450), (750,450), 2)
    pygame.draw.line(fenetre, (255,255,255), (575,130), (750,130), 2)
    pygame.draw.line(fenetre, (255,255,255), (575,210), (750,210), 2)
    pygame.draw.line(fenetre, (255,255,255), (575,290), (750,290), 2)
    pygame.draw.line(fenetre, (255,255,255), (575,370), (750,370), 2)
    #Main du joueur2 (gauche)
    pygame.draw.line(fenetre, (255,255,255), (225,50), (225,450), 2)
    pygame.draw.line(fenetre, (255,255,255), (50,50), (50,450), 2)
    pygame.draw.line(fenetre, (255,255,255), (50,50), (225,50), 2)
    pygame.draw.line(fenetre, (255,255,255), (50,450), (225,450), 2)
    pygame.draw.line(fenetre, (255,255,255), (50,130), (225,130), 2)
    pygame.draw.line(fenetre, (255,255,255), (50,210), (225,210), 2)
    pygame.draw.line(fenetre, (255,255,255), (50,290), (225,290), 2)
    pygame.draw.line(fenetre, (255,255,255), (50,370), (225,370), 2)
    #Text
    texte = police.render("Mon texte", True, (255, 255, 255))
    rect = texte.get_rect(center=(400, 400))
    fenetre.blit(texte, rect)

def getCase(x,y):
    if x>250 and x<350 and y>50 and y<150:
        return 1
    if x>350 and x<450 and y>50 and y<150:
        return 2
    if x>450 and x<550 and y>50 and y<150:
        return 3
    if x>250 and x<350 and y>150 and y<250:
        return 4
    if x>350 and x<450 and y>150 and y<250:
        return 5
    if x>450 and x<550 and y>150 and y<250:
        return 6
    if x>250 and x<350 and y>250 and y<350:
        return 7
    if x>350 and x<450 and y>250 and y<350:
        return 8
    if x>450 and x<550 and y>250 and y<350:
        return 9

while running:
    graphTable()
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
        if event.type==pygame.MOUSEBUTTONUP:
            x,y=event.pos

            nbCase=getCase(x,y)
            print(nbCase)


    pygame.display.flip()
    horloge.tick(60)