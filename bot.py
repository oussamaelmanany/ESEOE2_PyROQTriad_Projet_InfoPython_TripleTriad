from bot_random import BotRandom
class Bot:
    def __init__(self, difficulte):
        self.difficulte = difficulte

    def jouer(self, plateau, cartes):

        if self.difficulte <= 20:
            strategie = BotRandom()

            return strategie.jouer(plateau, cartes)