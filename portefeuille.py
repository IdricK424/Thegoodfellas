"""methode portefeuile"""
import bourse
import datetime
import exceptions as ex

todays = datetime.date.today()
class Portefeuille(bourse.Bourse):
    """classe portefeuille"""

    def __init__(self, bourse):
        """Constructeur"""
        self.bourse = bourse
        self.liquidites = 0
        self.titres = {}
        
    def déposer(self, montant, date_dep):
        """Methode deposer"""
        if date_dep is None:
            date_dep = todays
        if date_dep > todays:
            raise ex.ErreurDate()
        self.liquidites += montant
    
    def solde(self, date_s):
        """Methode solde"""
        if date_s is None:
            date_s = todays
        if date_s > todays:
            raise ex.ErreurDate()
        return self.liquidites
    
    def acheter(self, symbole, quantité, date_a):
        """Methode acheter"""
        if date_a is None:
            date_a = todays
        if date_a > todays:
            raise ex.ErreurDate()
        prix_achat = self.bourse.prix(symbole, date_a) * quantité

        if prix_achat > self.liquidites:
            raise ex.ErreurQuantité("Fonds insuffisants pour effectuer l'achat.")
        self.liquidites -= prix_achat
        if symbole not in self.titres:
            self.titres[symbole] = 0
        self.titres[symbole] += quantité

    def vendre(self, symbole, quantité, date_v):
        """Methode vendre"""
        if date_v is None:
            date_v = todays
        if date_v > todays:
            raise ex.ErreurDate()
        if symbole not in self.titres or self.titres[symbole] < quantité:
            raise ex.ErreurQuantité("Quantité insuffisante de titres à vendre.")
        prix_vente = self.bourse.prix(symbole, date_v) * quantité
        self.liquidites += prix_vente
        self.titres[symbole] -= quantité

    def valeur_totale(self, date_vt):
        """Methode valeur totale"""
        if  date_vt is None:
            date_vt = todays
        elif date_vt > todays:
            raise ex.ErreurDate()
        total_liquidites = self.solde(date_vt)
        for symbole, quantite in self.titres(date_vt).items():
            prix_unitaire = self.bourse.prix(symbole, date_vt)
            total_liquidites += quantite * prix_unitaire
        return total_liquidites
    
    def valeur_des_titres(self, symboles, date_vdt):
        """Methode valeur des titres"""
        if date_vdt is None:
            date_vdt = todays
        elif date_vdt > todays:
            raise ex.ErreurDate()
        total_titres = 0
        for symbole in symboles:
            if symbole in self.titres:
                prix = self.bourse.prix(symbole, date_vdt)
                total_titres += prix * self.titres[symbole]
        return total_titres
    
    def titres(self, date_t):
        if date_t is None:
            date_t = todays
        if date_t > todays:
            raise ex.ErreurDate() 
        return self.titres
        
    def valeur_projetée(self, date_pro, rendement):
        """Methode valeur projetee"""
        if date_pro is None:
            raise ex.ErreurDate()
        if date_pro <= todays:
            raise ex.ErreurDate()
        valeur_totale = self.valeur_totale(todays)
        if isinstance(rendement, float):
            valeur_totale *= (1 + rendement / 100) ** (date_pro.year - datetime.date.today().year)
            valeur_totale += 365 * self.liquidites * rendement / 100 * (date_pro - datetime.date.today()).days
        elif isinstance(rendement, dict):
            valeur_projetee = 0
            for symbole, quantite in self.titres(todays).items():
                rendement_titre = rendement.get(symbole, 0)
                valeur_titre = self.bourse.prix(symbole, date_pro) * quantite
                valeur_projetee += valeur_titre * (1 + rendement_titre / 100) ** (date_pro.year - todays.year)
            return valeur_projetee + self.liquidites * (1 + 0 / 100) ** (date_pro.year - todays.year)
        else:
            raise ValueError("Le rendement doit être soit un nombre (fixe) soit un dictionnaire (spécifique par titre).")
        