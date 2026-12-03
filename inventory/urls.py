from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('equipements/', views.equipement_list, name='equipement_list'),
    path('equipements/ajouter/', views.equipement_create, name='equipement_create'),
    path('equipements/<int:pk>/', views.equipement_detail, name='equipement_detail'),
    path('equipements/<int:pk>/modifier/', views.equipement_update, name='equipement_update'),
    path('equipements/<int:pk>/supprimer/', views.equipement_delete, name='equipement_delete'),
]
