from django import forms
from .models import Produit, Categorie, Client, Commande, ArticleCommande
from .widgets import ImagePreviewWidget


class ProduitForm(forms.ModelForm):
    class Meta:
        model = Produit
        fields = ['nom', 'description', 'prix', 'stock', 'actif', 'categorie', 'image']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'prix': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'actif': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'categorie': forms.Select(attrs={'class': 'form-control'}),
            # Ici on garde l'input file classique pour pouvoir cliquer dessus
            'image': forms.ClearableFileInput(attrs={
                'class': 'image-input form-control-file',
                'accept': 'image/*',
            }),
        }



class CategorieForm(forms.ModelForm):
    class Meta:
        model = Categorie
        fields = ['nom', 'description']


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['prenom', 'nom', 'email', 'telephone', 'adresse']
        widgets = {
            'prenom': forms.TextInput(attrs={'class': 'form-control'}),
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control'}),
            'adresse': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class CommandeForm(forms.ModelForm):
    class Meta:
        model = Commande
        fields = ['client', 'statut', 'prix_total']
        widgets = {
            'client': forms.Select(attrs={'class': 'form-control'}),
            'statut': forms.Select(attrs={'class': 'form-control'}),
            
            'prix_total': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),

        }
