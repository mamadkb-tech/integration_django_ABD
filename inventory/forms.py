from django import forms
from .models import Equipement


class EquipementForm(forms.ModelForm):
    class Meta:
        model = Equipement
        fields = ['code_inventaire', 'designation', 'categorie', 'marque',
                  'date_acquisition', 'etat', 'salle']
        widgets = {
            'code_inventaire': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ex : ISEP-PC-001'}),
            'designation': forms.TextInput(attrs={'class': 'form-control'}),
            'categorie': forms.Select(attrs={'class': 'form-select'}),
            'marque': forms.TextInput(attrs={'class': 'form-control'}),
            'date_acquisition': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}, format='%Y-%m-%d'),
            'etat': forms.Select(attrs={'class': 'form-select'}),
            'salle': forms.TextInput(attrs={'class': 'form-control'}),
        }
