class zoo:
    """
    Třída, která slouží k dědičnosti pro zaměstnance a žáky
    """
    def __init__(self, id: int, name: str, surname: str, age: int, gender: str):
        self.id = int(id)
        self.name = str(name)
        self.surname= str(surname)
        self.age = int(age)
        self.gender = str(gender)

class animal(zoo):
    def __init__(self, id: int, name: str, surname: str, age: int, gender: str, color: str, vybeh: int):
        super().__init__(id, name, surname, age, gender)
        self.color = str(color)
        self.vybeh = int(vybeh)

class employeed(zoo):
    def __init__(self, id: int, name: str, surname: str, age: int, gender: str, position: str, pay_grade: int):
        super().__init__(id, name, surname, age, gender)
        self.position = str(position)
        self.pay_grade = int(pay_grade)

    def mzda(self, odmeny: float):
        zakladni_mzdy = {
            10: 25000,
            11: 30000,
            12: 35000,
            13: 40000,
            14: 45000
        }
        zaklad = zakladni_mzdy.get(self.pay_grade, 25000)
        hruba_mzda = zaklad + odmeny

        socialni = hruba_mzda * 0.065
        zdravotni = hruba_mzda * 0.045
        dan = hruba_mzda * 0.15

        cista_mzda = hruba_mzda - socialni - zdravotni - dan

        return {
            "zaklad": zaklad,
            "odmeny": odmeny,
            "hruba_mzda": hruba_mzda,
            "socialni": round(socialni, 2),
            "zdravotni": round(zdravotni, 2),
            "dan": round(dan, 2),
            "cista_mzda": round(cista_mzda, 2)
        }
    
    def vypis(self):
        return f"ID zvířete: {self.id} \nJméno: {self.name} \nPříjmení: {self.surname} \nVěk: {self.age} \n Pohlaví: {self.gender} \nBarva: {self.color} Kč, \nČíslo výbehu: {self.vybeh()}"

seznam_zviratazamestnanc = [
    tygr = animal(1, "Jan", "Novák", 15, "Kluk", "Bílá", 1)
    had = animal(4, "Pepa", "Dobříš", 8, "Kluk", "Tmavě šedá", 7)
    zirafa = animal(5, "Petra", "Vysoká", 16, "Žena", "Oranžovo-černá", 15)
    zebra = animal(48, "Lenka", "Barevná", 21, "Žena", "Bílo-černá", 3)
    medved = animal(77, "Arnošt", "Král", 17, "Kluk", "Bílá", 16)
    veterinar = employeed(4, "Jan", "Řek", 46, "Kluk", "Veterinář", 14)
    prodejce_vstupenek = employeed(15, "Radka", "Nová", 32, "Žena", 12)
]


print("------------------------")
print(seznam_zviratazamestnancu[0])
print("------------------------")

for animal in seznam_zviratazamestnancu:
    print(animal.vypis())