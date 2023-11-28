import bourse
import datetime

class Portefeuille(bourse.Bourse):

    def __init__(self, bourse):
        self.bourse = bourse

    def déposer(montant, date_dep):
        if not date_dep:
            date_dep = datetime.date.today()
        if date_dep > datetime.date.today():
            raise ValueError()
    
    def solde(date_s):
        if not date_s:
            date_s = datetime.date.today()
        if date_s > datetime.date.today():
            raise ValueError()

    def acheter(symbole, quantité, date_a):
        if not date_a:
            date_a = datetime.date.today()
        if date_a > datetime.date.today():
            raise ValueError()

    def vendre(symbole, quantité, date_v):
        if not date_v:
            date_v = datetime.date.today()
        if date_v > datetime.date.today():
            raise ValueError()
        
    def valeur_totale(date_vt):
        if not date_vt:
            date_vt = datetime.date.today()
        if date_vt > datetime.date.today():
            raise ValueError()
        
    def valeur_des_titres(symboles, date_vdt):
        if not date_vdt:
            date_vdt = datetime.date.today()
        if date_vdt > datetime.date.today():
            raise ValueError()
        
    
    def titres(date_t):
        if not date_t:
            date_t = datetime.date.today()
        if date_t > datetime.date.today():
            raise ValueError() 
        
    def valeur_projetée(date_pro, rendement):
        pass