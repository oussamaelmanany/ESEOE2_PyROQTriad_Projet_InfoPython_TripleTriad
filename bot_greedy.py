from bot_random import BotRandom
class BotGreedy(BotRandom):
    def calculer_captures(self, plateau, carte, position):
        i, j = position
        captures = 0
        if i > 0:
            voisin = plateau[i-1][j]

            if voisin is not None:
                proprietaire, adversaire = voisin

                if proprietaire == "Joueur":
                    if carte.top > adversaire.bottom:
                        captures += 1

        if i < 2:
            voisin = plateau[i+1][j]

            if voisin is not None:
                proprietaire, adversaire = voisin

                if proprietaire == "Joueur":
                    if carte.bottom > adversaire.top:
                        captures += 1
        if j > 0:
            voisin = plateau[i][j-1]

            if voisin is not None:
                proprietaire, adversaire = voisin

                if proprietaire == "Joueur":
                    if carte.left > adversaire.right:
                        captures += 1
        if j < 2:
            voisin = plateau[i][j+1]

            if voisin is not None:
                proprietaire, adversaire = voisin

                if proprietaire == "Joueur":
                    if carte.right > adversaire.left:
                        captures += 1
        return captures
    def meilleur_coup(self, plateau, cartes):
        meilleur_score = -1
        meilleure_carte = None
        meilleure_position = None
        for carte in cartes:
            for position in self.cases_vides(plateau):
                score = self.calculer_captures(
                    plateau, carte, position
                )
                if score > meilleur_score:
                    meilleur_score = score
                    meilleure_carte = carte
                    meilleure_position = position

        if meilleure_carte is None:
            return None
        return meilleure_carte, meilleure_position
    
    def jouer(self, plateau, cartes):
        resultat = self.meilleur_coup(plateau, cartes)
        if resultat is None:
            return None
        carte, position = resultat
        i, j = position

        plateau[i][j] = ("Bot", carte)
        cartes.remove(carte)
        if i > 0:
            voisin = plateau[i-1][j]

            if voisin is not None:
                proprietaire, adversaire = voisin

                if proprietaire == "Joueur":
                    if carte.top > adversaire.bottom:
                        plateau[i-1][j] = ("Bot", adversaire)

        if i < 2:
            voisin = plateau[i+1][j]

            if voisin is not None:
                proprietaire, adversaire = voisin

                if proprietaire == "Joueur":
                    if carte.bottom > adversaire.top:
                        plateau[i+1][j] = ("Bot", adversaire)

        if j > 0:
            voisin = plateau[i][j-1]

            if voisin is not None:
                proprietaire, adversaire = voisin

                if proprietaire == "Joueur":
                    if carte.left > adversaire.right:
                        plateau[i][j-1] = ("Bot", adversaire)

        if j < 2:
            voisin = plateau[i][j+1]

            if voisin is not None:
                proprietaire, adversaire = voisin

                if proprietaire == "Joueur":
                    if carte.right > adversaire.left:
                        plateau[i][j+1] = ("Bot", adversaire)

        return carte, position