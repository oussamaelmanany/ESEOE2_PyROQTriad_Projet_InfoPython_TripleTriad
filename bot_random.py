import random
class BotRandom:
    def choisir_carte(self, cartes):
        return random.choice(cartes)

    def cases_vides(self, plateau):
        cases = []

        for i in range(3):
            for j in range(3):
                if plateau[i][j] is None:
                    cases.append((i, j))
        return cases
    
    def choisir_position(self, plateau):
        cases = self.cases_vides(plateau)
        return random.choice(cases)
    
    def jouer(self, plateau, cartes):
        if not cartes or not self.cases_vides(plateau):
            return None
        carte = self.choisir_carte(cartes)
        position = self.choisir_position(plateau)
        i, j = position
        plateau[i][j] = carte
        cartes.remove(carte)

        return carte, position

