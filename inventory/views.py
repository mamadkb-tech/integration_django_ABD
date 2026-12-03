from django.contrib import messages
from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect

from .forms import EquipementForm
from .models import Equipement


def dashboard(request):
    context = {
        'total': Equipement.objects.count(),
        'disponibles': Equipement.objects.filter(etat='Disponible').count(),
        'en_panne': Equipement.objects.filter(etat='En panne').count(),
        'en_maintenance': Equipement.objects.filter(etat='En maintenance').count(),
    }
    return render(request, 'inventory/dashboard.html', context)


def equipement_list(request):
    q = request.GET.get('q', '').strip()
    categorie = request.GET.get('categorie', '')
    etat = request.GET.get('etat', '')

    equipements = Equipement.objects.all()
    if q:
        equipements = equipements.filter(
            Q(designation__icontains=q) | Q(code_inventaire__icontains=q)
        )
    if categorie:
        equipements = equipements.filter(categorie=categorie)
    if etat:
        equipements = equipements.filter(etat=etat)

    context = {
        'equipements': equipements,
        'q': q,
        'categorie': categorie,
        'etat': etat,
        'categories': Equipement.CATEGORIES,
        'etats': Equipement.ETATS,
    }
    return render(request, 'inventory/equipement_list.html', context)


def equipement_detail(request, pk):
    equipement = get_object_or_404(Equipement, pk=pk)
    return render(request, 'inventory/equipement_detail.html', {'equipement': equipement})


def equipement_create(request):
    if request.method == 'POST':
        form = EquipementForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Équipement ajouté avec succès.')
            return redirect('equipement_list')
    else:
        form = EquipementForm()
    return render(request, 'inventory/equipement_form.html',
                  {'form': form, 'titre': 'Ajouter un équipement'})


def equipement_update(request, pk):
    equipement = get_object_or_404(Equipement, pk=pk)
    if request.method == 'POST':
        form = EquipementForm(request.POST, instance=equipement)
        if form.is_valid():
            form.save()
            messages.success(request, 'Équipement modifié avec succès.')
            return redirect('equipement_list')
    else:
        form = EquipementForm(instance=equipement)
    return render(request, 'inventory/equipement_form.html',
                  {'form': form, 'titre': 'Modifier l’équipement', 'equipement': equipement})


def equipement_delete(request, pk):
    equipement = get_object_or_404(Equipement, pk=pk)
    if request.method == 'POST':
        equipement.delete()
        messages.success(request, 'Équipement supprimé avec succès.')
        return redirect('equipement_list')
    return render(request, 'inventory/equipement_confirm_delete.html', {'equipement': equipement})
