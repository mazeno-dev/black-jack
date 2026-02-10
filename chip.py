class Chip:

    chip = {"yellow": 1000,  "purple": 500, "black": 100, "green": 25,  "red": 5, "white": 1}

    def __init__(self, color):
        self.color = color.lower()

    def __len__(self):
        return self.chip[self.color]

    def __str__(self):
        return self.color

