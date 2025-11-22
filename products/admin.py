from django.contrib import admin
from .models import *

# ------------------- Categorie -------------------
@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ('nom', 'description', 'cree_le', 'modifie_le')
    search_fields = ('nom', 'description')
    list_filter = ('cree_le', 'modifie_le')  # dates only in list_filter, not search_fields


# ------------------- Produit -------------------
@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ('nom', 'description', 'categorie', 'image', 'prix', 'stock', 'actif', 'cree_le', 'modifie_le')
    search_fields = ('nom', 'categorie__nom')
    list_filter = ('categorie', 'actif', 'cree_le', 'modifie_le')
    list_editable = ('prix', 'stock', 'actif')


# ------------------- Client -------------------
@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('prenom', 'nom', 'email', 'telephone', 'adresse', 'cree_le', 'modifie_le')
    search_fields = ('prenom', 'nom', 'email')
    list_filter = ('cree_le', 'modifie_le')


# ------------------- Commande -------------------
@admin.register(Commande)
class CommandeAdmin(admin.ModelAdmin):
    list_display = ('id', 'client', 'statut', 'prix_total', 'cree_le', 'modifie_le')
    search_fields = ('client__prenom', 'client__nom')
    list_filter = ('statut', 'cree_le', 'modifie_le')


# ------------------- ArticleCommande -------------------
@admin.register(ArticleCommande)
class ArticleCommandeAdmin(admin.ModelAdmin):
    list_display = ('commande', 'produit', 'quantite', 'prix', 'cree_le', 'modifie_le')
    search_fields = ('produit__nom', 'commande__id')
    list_filter = ('cree_le', 'modifie_le')
