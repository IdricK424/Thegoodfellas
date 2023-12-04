import bourse
import datetime
import exceptions as ex

class Portefeuille(bourse.Bourse):

    def __init__(self, bourse):
        self.bourse = bourse

    def déposer(self, montant, date_dep):
        if date_dep is None:
            date_dep = datetime.date.today()
        if date_dep > datetime.date.today():
            raise ex.ErreurDate()
    
    def solde(self, date_s):
        if date_s is None:
            date_s = datetime.date.today()
        if date_s > datetime.date.today():
            raise ex.ErreurDate()

    def acheter(self, symbole, quantité, date_a):
        if date_a is None:
            date_a = datetime.date.today()
        if date_a > datetime.date.today():
            raise ex.ErreurDate()

    def vendre(self, symbole, quantité, date_v):
        if date_v is None:
            date_v = datetime.date.today()
        if date_v > datetime.date.today():
            raise ex.ErreurDate()
        
    def valeur_totale(self, date_vt):
        if  date_vt is None:
            date_vt = datetime.date.today()
        elif date_vt > datetime.date.today():
            raise ex.ErreurDate()
        total_liquidites = self.solde(date_vt)
        for symbole, quantite in self.titres(date_vt).items():
            prix_unitaire = self.bourse.prix(symbole, date_vt)
            total_liquidites += quantite * prix_unitaire
        return total_liquidites
    
    def valeur_des_titres(self, symboles, date_vdt):
        if date_vdt is None:
            date_vdt = datetime.date.today()
        elif date_vdt > datetime.date.today():
            raise ex.ErreurDate()
        valeur_titres = self.solde(date_vdt)
        for symbole, quantite in self.titres(date_vdt).items():
            if symbole in symboles:
                prix_unitaire = self.bourse.prix(symbole, date_vdt)
                valeur_titres += quantite * prix_unitaire
        return valeur_titres
    
    def titres(self, date_t):
        if date_t is None:
            date_t = datetime.date.today()
        if date_t > datetime.date.today():
            raise ex.ErreurDate()
        quantites_titres = {}
        for transaction in self.transactions:
            if transaction['date'] <= date_t:
                symbole = transaction['symbole']
                quantite = transaction['quantite']

                if symbole not in quantites_titres:
                    quantites_titres[symbole] = 0

                if transaction['type'] == 'achat':
                    quantites_titres[symbole] += quantite
                elif transaction['type'] == 'vente':
                    quantites_titres[symbole] -= quantite
        return quantites_titres
        
    def valeur_projetée(self, date_pro, rendement):
        if date_pro is None:
            raise ex.ErreurDate()
        if date_pro <= datetime.date.today():
            raise ex.ErreurDate()
        valeur_totale = self.valeur_totale(datetime.date.today())
        if isinstance(rendement, float):
            return valeur_totale * (1 + rendement / 100) ** (date_pro.year - datetime.date.today().year)
        elif isinstance(rendement, dict):
            valeur_projetee = 0
            for symbole, quantite in self.titres(datetime.date.today()).items():
                rendement_titre = rendement.get(symbole, 0)
                valeur_titre = self.bourse.prix(symbole, date_pro) * quantite
                valeur_projetee += valeur_titre * (1 + rendement_titre / 100) ** (date_pro.year - datetime.date.today().year)
            return valeur_projetee + self.liquidites * (1 + 0 / 100) ** (date_pro.year - datetime.date.today().year)
        else:
            raise ValueError("Le rendement doit être soit un nombre (fixe) soit un dictionnaire (spécifique par titre).")
        