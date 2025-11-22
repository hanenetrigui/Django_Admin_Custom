from django.db import models

# ------------------- Categorie -------------------
class Categorie(models.Model):
    nom = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True)
    cree_le = models.DateTimeField(auto_now_add=True)
    modifie_le = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'categorie'
        ordering = ['nom']
        verbose_name_plural = 'Catégories'

    def __str__(self):
        return self.nom


# ------------------- Produit -------------------
class Produit(models.Model):
    nom = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    actif = models.BooleanField(default=True)
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE, related_name='produits')
    image = models.ImageField(upload_to='produits/', blank=True, null=True)
    cree_le = models.DateTimeField(auto_now_add=True)
    modifie_le = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'produit'
        ordering = ['nom']
        verbose_name_plural = 'Produits'

    def __str__(self):
        return self.nom


# ------------------- Client -------------------
class Client(models.Model):
    prenom = models.CharField(max_length=100)
    nom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=20, blank=True)
    adresse = models.TextField(blank=True)
    cree_le = models.DateTimeField(auto_now_add=True)
    modifie_le = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'client'
        ordering = ['nom', 'prenom']
        verbose_name_plural = 'Clients'

    def __str__(self):
        return f"{self.prenom} {self.nom}"


# ------------------- Commande -------------------
class Commande(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='commandes')
    statut = models.CharField(
        max_length=20,
        choices=(
            ('en_attente', 'En attente'),
            ('en_cours', 'En cours'),
            ('expedie', 'Expédié'),
            ('termine', 'Terminé'),
            ('annule', 'Annulé')
        ),
        default='en_attente'
    )
    prix_total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    cree_le = models.DateTimeField(auto_now_add=True)
    modifie_le = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'commande'
        ordering = ['-cree_le']
        verbose_name_plural = 'Commandes'

    def __str__(self):
        return f"Commande #{self.id} - {self.client.prenom}"


# ------------------- Article de Commande -------------------
class ArticleCommande(models.Model):
    commande = models.ForeignKey(Commande, on_delete=models.CASCADE, related_name='articles')
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField(default=1)
    prix = models.DecimalField(max_digits=10, decimal_places=2)  # prix au moment de la commande
    cree_le = models.DateTimeField(auto_now_add=True)
    modifie_le = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'article_commande'
        ordering = ['commande', 'produit']
        verbose_name_plural = 'Articles de Commande'
        unique_together = ['commande', 'produit']

    def __str__(self):
        return f"{self.quantite} x {self.produit.nom} ({self.commande.id})"
