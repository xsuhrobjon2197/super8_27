#9-m
class Kompyuter:
    def __init__(self, nomi):
        self.nomi = nomi

    def yoqish(self):
        print("Yoqildi")


class Noutbuk(Kompyuter):
    def yoqish(self):
        super().yoqish()
        print("Noutbuk ishga yushdi")

a = Kompyuter("HP")
a.yoqish()
