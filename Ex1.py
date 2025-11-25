from dataclasses import dataclass, asdict
import json

@dataclass(frozen=True, slots=True, order=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    def promo(self, prix_reduit):
        return Livre(self.titre, self.auteur, self.annee, prix_reduit)

    @staticmethod
    def from_json(chaine):
        data = json.loads(chaine)
        return Livre(data["titre"], data["auteur"], data["annee"], data["prix"])

if __name__ == "__main__":
    livre = Livre("1984", "George Orwell", 1949, 9.90)
    print(livre.to_json())
    livre2 = livre.promo(5.90)
    print(livre2.to_json())
    chaine = '{"titre": "Dune", "auteur": "Frank Herbert", "annee": 1965, "prix": 12.5}'
    livre3 = Livre.from_json(chaine)
    print(livre3.to_json())
    print(livre2 < livre3)
