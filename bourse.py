import requests
import json
import datetime
import exceptions as ex


class Bourse:
    def __init__(self):
        # Vous pouvez initialiser des variables nécessaires ici
        pass

    def prix(self, symbole, date):
        date_aujourdhui = datetime.date.today()

        if date > date_aujourdhui:
            raise ex.ErreurDate("La date spécifiée est postérieure à la date du jour.")

        date_début = date.strftime('%Y-%m-%d')
        date_fin = date_aujourdhui.strftime('%Y-%m-%d')

        historiques = self.produire_historique(symbole, date_début, date_fin, 'fermeture')
        valeur = self.prix_recent(historiques, date)

        return valeur

    

    def produire_historique(symboles, début, fin, valeur_desiree):
        
        """fonction qui interagir avec le serveur du cours 
        afin de récupérer l'historique des symboles désirés"""
        url = f'https://pax.ulaval.ca/action/{symboles}/historique/'
        params = {
            
            'début': début,
            'fin': fin,
        }
        response = requests.get(url=url, params=params)
        if response.status_code == 200:
            
            data = json.loads(response.text)
            historique = data.get('historique', {})
            result = [(date, values[valeur_desiree]) for date, values in historique.items()]
            return result
        print(f"Erreur lors de la récupération des données pour {symboles}: {response.text}")
        return []

    def prix_recent(historique, date):
        for date_histo, valeur in historique:
            if date_histo <= date.strftime('%Y-%m-%d'):
                return valeur

# Testez votre implémentation
if __name__ == "__main__":
    bourse_instance = Bourse()
    symbole_test = "AAPL"  # Remplacez par le symbole boursier de votre choix
    date_test = datetime.date(2023, 1, 1)  # Remplacez par la date de votre choix

    try:
        prix_fermeture = bourse_instance.prix(symbole_test, date_test)
        print(f"Le prix de fermeture de {symbole_test} le {date_test} est : ${prix_fermeture:.2f}")
    except ex.ErreurDate as e:
        print(f"Erreur: {e}")