"""Importatipn des modules"""
import bourse
import datetime
import exceptions as ex

todays = datetime.date.today()
"""Création de la classe Portefeuille"""
class Portefeuille(bourse.Bourse):

    def __init__(self, bourse):
        self.bourse = bourse
        self.liquidites = 0

#Création de la Méthode déposer
    def déposer(self, montant, date_dep):
        depot = 0
        if date_dep is None:
            date_dep = todays
        if date_dep > todays:
            raise ex.ErreurDate()
        depot += montant
        
        
    #Création de la Méthode solde
    def solde(self, date_s):
        if date_s is None:
            date_s = todays
        if date_s > todays:
            raise ex.ErreurDate()
        solde_liquidites = self.liquidites 

    #Création de la Méthode acheter
    def acheter(self, symbole, quantité, date_a):
        if date_a is None:
            date_a = todays
        if date_a > todays:
            raise ex.ErreurDate()

    #Création de la Méthode vendre
    def vendre(self, symbole, quantité, date_v):
        if date_v is None:
            date_v = todays
        if date_v > todays:
            raise ex.ErreurDate()
    
    #Création de la Méthode valeur totale   
    def valeur_totale(self, date_vt):
        if  date_vt is None:
            date_vt = todays
        elif date_vt > todays:
            raise ex.ErreurDate()
        total_liquidites = self.solde(date_vt)
        for symbole, quantite in self.titres(date_vt).items():
            prix_unitaire = self.bourse.prix(symbole, date_vt)
            total_liquidites += quantite * prix_unitaire
        return total_liquidites
    
    #Création de la Méthode valeur des titres 
    def valeur_des_titres(self, symboles, date_vdt):
        if date_vdt is None:
            date_vdt = todays
        elif date_vdt > todays:
            raise ex.ErreurDate()
        valeur_titres = self.solde(date_vdt)
        for symbole, quantite in self.titres(date_vdt).items():
            if symbole in symboles:
                prix_unitaire = self.bourse.prix(symbole, date_vdt)
                valeur_titres += quantite * prix_unitaire
        return valeur_titres
    
    #Création de la Méthode titres
    def titres(self, date_t):
        if date_t is None:
            date_t = todays
        if date_t > todays:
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
    
    #Création de la Méthode valeur projetée     
    def valeur_projetée(self, date_pro, rendement):
        if date_pro is None:
            raise ex.ErreurDate()
        if date_pro <= todays:
            raise ex.ErreurDate()
        valeur_totale = self.valeur_totale(todays)
        if isinstance(rendement, float):
            return valeur_totale * (1 + rendement / 100) ** (date_pro.year - todays.year)
        elif isinstance(rendement, dict):
            valeur_projetee = 0
            for symbole, quantite in self.titres(todays).items():
                rendement_titre = rendement.get(symbole, 0)
                valeur_titre = self.bourse.prix(symbole, date_pro) * quantite
                valeur_projetee += valeur_titre * (1 + rendement_titre / 100) ** (date_pro.year - todays.year)
            return valeur_projetee + self.liquidites * (1 + 0 / 100) ** (date_pro.year - todays.year)
        else:
            raise ValueError("Le rendement doit être soit un nombre (fixe) soit un dictionnaire (spécifique par titre).")
        