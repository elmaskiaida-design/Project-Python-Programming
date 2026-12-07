import json
from datetime import date

class Item:
    def __init__(self, titel, genre, rating, datum=None):
        self.titel = titel
        self.genre = genre
        self.rating = rating
        self.datum = datum if datum else date.today()
        self.status = "bezig"

    def voortgang(self):
        return 0.0

    def __str__(self):
        return f"{self.titel} ({self.genre}), rating {self.rating}"


class Boek(Item):
    def __init__(self, titel, genre, rating, paginas_totaal, paginas_gelezen=0, datum=None):
        super().__init__(titel, genre, rating, datum)
        self.paginas_totaal = paginas_totaal
        self.paginas_gelezen = paginas_gelezen

    def voortgang(self):
        if self.paginas_totaal == 0:
            return 0.0
        return self.paginas_gelezen / self.paginas_totaal * 100

class Film(Item):
    def __init__(self, titel, genre, rating, duur, datum=None):
       super().__init__ (titel, genre, rating, datum)
       self.duur = duur
        
class Serie(Item):
    def __init__ (self, titel, genre, rating, seizoenen, datum=None):
        super().__init__ (titel, genre, rating, datum)
        self.seizoenen = seizoenen

KLASSEN = {"Boek": Boek, "Film": Film, "Serie": Serie}

def opslaan(items):
    lijst = []
    for i in items:
        d = dict(vars(i))
        d["datum"] = str(i.datum)
        d["type"] = type(i).__name__
        lijst.append(d)
    with open ("items.json","w", encoding="utf-8") as f:
         json.dump(lijst, f, indent=4)
    print("opgeslagen")

def inlezen():
    try:
        with open ("items.json","r", encoding="utf-8") as f:
             lijst = json.load(f)
    except FileNotFoundError:
        return []
    items = []
    for d in lijst:
        klasse = KLASSEN[d.pop("type")]
        status = d.pop("status")
        d["datum"] = date.fromisoformat(d["datum"])
        item = klasse (**d)
        item.status = status
        items.append(item)
    return items

if __name__ =="__main__":
    items = inlezen()

    while True:
        print("\n1. toevoegen\n2. Tonen\n3. Opslaan\n4. Stoppen")
        keuze = input("Keuze: ")

        if keuze == "1":
            soort = input("Boek, film of serie? (b/f/s): ").lower()
            try: 
                titel = input("Titel: ")
                genre = input("Genre: ")
                rating = int(input("rating: "))
                if rating < 1 or rating > 10:
                    print("Rating moet tussen 1 en 10 liggen.")
                    continue
                if soort == "b":
                    items.append(Boek(titel, genre, rating, int(input("Aantal pagina's: "))))
                elif soort == "f":
                     items.append(Film(titel, genre, rating, int(input("Duur in minuten: "))))
                elif soort == "s":
                      items.append(Serie(titel, genre, rating, int(input("Aantal seizoenen: "))))
                else:
                     print("Ongeldige keuze.")
            except ValueError:
                print("Geef een geldig getal in.")

        elif keuze == "2":
             if not items:
                 print("Nog geen items.")
             for i in items:
                 print(type(i).__name__ +":", i)

        elif keuze =="3":
             opslaan(items)

        elif keuze =="4":
            break

        else:
            print("Ongeldige keuze.")
                                         
                                         
                                             
                                         
                                      
