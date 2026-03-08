class Voiture:
    def __init__(self, matricule, annee, marque, kilometrage):
        self.matricule = matricule
        self.annee = annee
        self.marque = marque
        self.kilometrage = kilometrage
        self.chauffeur = None

    def afficherInformations(self):
        print("Matricule:", self.matricule)
        print("Année:", self.annee)
        print("Marque:", self.marque)
        print("Kilométrage:", self.kilometrage)

        if self.chauffeur:
            print("Chauffeur:", self.chauffeur.nom)
        else:
            print("Pas de chauffeur")


class Employe:
    def __init__(self, numeroPermis, nom, prenom):
        self.numeroPermis = numeroPermis
        self.nom = nom
        self.prenom = prenom
        self.voitureService = None

    def afficherInformations(self):
        print("Permis:", self.numeroPermis)
        print("Nom:", self.nom)
        print("Prénom:", self.prenom)

        if self.voitureService:
            print("Voiture:", self.voitureService.matricule)
        else:
            print("Pas de voiture de service")

    def affecterVoiture(self, voiture):
        if self.voitureService:
            print("Cet employé possède déjà une voiture.")
            return

        if voiture.chauffeur:
            print("Cette voiture est déjà attribuée.")
            return

        self.voitureService = voiture
        voiture.chauffeur = self
        print("Voiture attribuée avec succès.")

    def retirerVoiture(self):
        if self.voitureService is None:
            print("Aucune voiture à retirer.")
            return

        self.voitureService.chauffeur = None
        self.voitureService = None
        print("Voiture retirée.")



e1 = Employe("12345", "aymen", "amine")
e2 = Employe("67890", "walid", "nano")


v1 = Voiture("AA111", 2022, "Toyota", 15000)
v2 = Voiture("BB222", 2021, "BMW", 20000)


e1.afficherInformations()
v1.afficherInformations()





e1.affecterVoiture(v1)




e1.afficherInformations()
v1.afficherInformations()




e1.retirerVoiture()


e1.afficherInformations()
v1.afficherInformations()