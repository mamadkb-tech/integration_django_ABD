from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import Equipement


class EquipementTests(TestCase):
    def setUp(self):
        self.e = Equipement.objects.create(
            code_inventaire='T-001', designation='PC test', categorie='Ordinateur',
            marque='Dell', date_acquisition=date(2024, 1, 1), etat='Disponible', salle='S1')
        Equipement.objects.create(
            code_inventaire='T-002', designation='Imprimante test', categorie='Imprimante',
            marque='HP', date_acquisition=date(2024, 2, 1), etat='En panne', salle='S2')

    def test_pages(self):
        for name, args in [('dashboard', []), ('equipement_list', []), ('equipement_create', []),
                           ('equipement_detail', [self.e.pk]), ('equipement_update', [self.e.pk]),
                           ('equipement_delete', [self.e.pk])]:
            self.assertEqual(self.client.get(reverse(name, args=args)).status_code, 200)

    def test_create_redirects_to_list(self):
        r = self.client.post(reverse('equipement_create'), dict(
            code_inventaire='T-003', designation='Switch', categorie='Réseau', marque='Cisco',
            date_acquisition='2024-03-01', etat='Disponible', salle='S3'))
        self.assertRedirects(r, reverse('equipement_list'))
        self.assertEqual(Equipement.objects.count(), 3)

    def test_update_etat_and_dashboard(self):
        self.client.post(reverse('equipement_update', args=[self.e.pk]), dict(
            code_inventaire='T-001', designation='PC test', categorie='Ordinateur', marque='Dell',
            date_acquisition='2024-01-01', etat='En maintenance', salle='S1'))
        r = self.client.get(reverse('dashboard'))
        self.assertEqual(r.context['en_maintenance'], 1)
        self.assertEqual(r.context['disponibles'], 0)
        self.assertEqual(r.context['total'], 2)

    def test_search_and_filters(self):
        url = reverse('equipement_list')
        self.assertEqual(len(self.client.get(url, {'q': 'T-002'}).context['equipements']), 1)
        self.assertEqual(len(self.client.get(url, {'categorie': 'Ordinateur'}).context['equipements']), 1)
        self.assertEqual(len(self.client.get(url, {'etat': 'En panne'}).context['equipements']), 1)
        r = self.client.get(url, {'q': 'zzz'})
        self.assertContains(r, 'Aucun équipement ne correspond')

    def test_delete_needs_confirmation(self):
        url = reverse('equipement_delete', args=[self.e.pk])
        self.client.get(url)
        self.assertEqual(Equipement.objects.count(), 2)
        self.assertRedirects(self.client.post(url), reverse('equipement_list'))
        self.assertEqual(Equipement.objects.count(), 1)

    def test_code_unique(self):
        r = self.client.post(reverse('equipement_create'), dict(
            code_inventaire='T-001', designation='x', categorie='Autre', marque='x',
            date_acquisition='2024-03-01', etat='Disponible', salle='x'))
        self.assertEqual(r.status_code, 200)
