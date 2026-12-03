from django.db import models


class Equipement(models.Model):
    CATEGORIES = [
        ('Ordinateur', 'Ordinateur'),
        ('Imprimante', 'Imprimante'),
        ('Vidéoprojecteur', 'Vidéoprojecteur'),
        ('Réseau', 'Réseau'),
        ('Autre', 'Autre'),
    ]
    ETATS = [
        ('Disponible', 'Disponible'),
        ('En panne', 'En panne'),
        ('En maintenance', 'En maintenance'),
    ]

    code_inventaire = models.CharField('Code d’inventaire', max_length=30, unique=True)
    designation = models.CharField('Désignation', max_length=150)
    categorie = models.CharField('Catégorie', max_length=30, choices=CATEGORIES)
    marque = models.CharField('Marque', max_length=100)
    date_acquisition = models.DateField('Date d’acquisition')
    etat = models.CharField('État', max_length=20, choices=ETATS, default='Disponible')
    salle = models.CharField('Salle / bureau', max_length=100)

    class Meta:
        ordering = ['code_inventaire']
        verbose_name = 'Équipement'
        verbose_name_plural = 'Équipements'

    def __str__(self):
        return f"{self.code_inventaire} - {self.designation}"
