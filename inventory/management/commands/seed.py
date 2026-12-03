from datetime import date

from django.core.management.base import BaseCommand

from inventory.models import Equipement

DATA = [
    ('ISEP-PC-001', 'Ordinateur de bureau Dell OptiPlex', 'Ordinateur', 'Dell', date(2023, 9, 12), 'Disponible', 'Labo informatique 1'),
    ('ISEP-PC-002', 'Ordinateur portable HP ProBook', 'Ordinateur', 'HP', date(2024, 1, 20), 'En panne', 'Bureau administration'),
    ('ISEP-IMP-001', 'Imprimante laser LaserJet Pro', 'Imprimante', 'HP', date(2022, 11, 5), 'Disponible', 'Secrétariat'),
    ('ISEP-VP-001', 'Vidéoprojecteur EB-X06', 'Vidéoprojecteur', 'Epson', date(2023, 3, 18), 'En maintenance', 'Salle 12'),
    ('ISEP-RES-001', 'Switch 24 ports Catalyst', 'Réseau', 'Cisco', date(2021, 6, 30), 'Disponible', 'Salle serveur'),
    ('ISEP-AUT-001', 'Onduleur 1500 VA', 'Autre', 'APC', date(2024, 5, 2), 'Disponible', 'Labo informatique 2'),
]


class Command(BaseCommand):
    help = 'Insère des équipements de démonstration.'

    def handle(self, *args, **options):
        n = 0
        for code, des, cat, marque, d, etat, salle in DATA:
            _, created = Equipement.objects.get_or_create(
                code_inventaire=code,
                defaults=dict(designation=des, categorie=cat, marque=marque,
                              date_acquisition=d, etat=etat, salle=salle))
            n += created
        self.stdout.write(self.style.SUCCESS(f'{n} équipement(s) ajouté(s).'))
