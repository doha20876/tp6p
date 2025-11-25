from dataclasses import dataclass, asdict
import json

@dataclass(frozen=True, slots=True, order=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    def est_classique(self):
        return self.annee < 2000

    @staticmethod
    def from_json(chaine):
        data = json.loads(chaine)
        return Film(data["titre"], data["realisateur"], data["annee"], data["note"])
