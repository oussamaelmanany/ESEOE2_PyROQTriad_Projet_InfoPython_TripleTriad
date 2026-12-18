from bot_greedy import BotGreedy

class Carte:
    def __init__(self, name, top, left, bottom, right):
        self.name = name
        self.top = top
        self.left = left
        self.bottom = bottom
        self.right = right
kaaris = Carte("Kaaris", 10, 9, 7, 2)
satan = Carte("Satan", 2, 6, 10, 6)
homer = Carte("Homer", 0, 0, 0, 0)
cartes = [kaaris, satan]

plateau = [
    [None, ("Joueur", homer), None],
    [("Joueur", satan), None, None],
    [None, None, None]
]

bot = BotGreedy()
resultat = bot.meilleur_coup(plateau, cartes)
if resultat is not None:
    carte, position = resultat
    print("Meileure carte :", carte.name)
    print("Meilleure position :", position)
    score = bot.calculer_captures(plateau, carte, position)
    print("Nombre de captures :", score)