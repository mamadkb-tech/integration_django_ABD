from django.contrib import admin
from .models import Equipement


@admin.register(Equipement)
class EquipementAdmin(admin.ModelAdmin):
    list_display = ('code_inventaire', 'designation', 'categorie', 'etat', 'salle')
    list_filter = ('categorie', 'etat')
    search_fields = ('code_inventaire', 'designation')
