from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import logout
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView
from django.forms import inlineformset_factory
from .models import Categorie, Produit, Client, Commande, ArticleCommande
from .forms import ProduitForm, CategorieForm, ClientForm, CommandeForm


def dashboard(request):
    """Dashboard: counts and recent items for display."""
    context = {
        'products_count': Produit.objects.count(),
        'categories_count': Categorie.objects.count(),
        'clients_count': Client.objects.count(),
        'orders_count': Commande.objects.count(),
        'recent_products': Produit.objects.order_by('-cree_le')[:6],
        'recent_orders': Commande.objects.order_by('-cree_le')[:6],
    }
    return render(request, 'products/index.html', context)


def product_list(request):
    # basic search support via ?q=term
    q = request.GET.get('q', '').strip()
    products = Produit.objects.select_related('categorie').all()
    if q:
        products = products.filter(nom__icontains=q) | products.filter(description__icontains=q) | products.filter(categorie__nom__icontains=q)
    return render(request, 'product_list.html', {'products': products, 'search_query': q})


def logout_view(request):
    """Log the user out and redirect to login page."""
    logout(request)
    return redirect('login')


def product_detail(request, product_id):
    product = get_object_or_404(Produit, pk=product_id)
    return render(request, 'product_detail.html', {'product': product, 'product_id': product_id})


def category_list(request):
    categories = Categorie.objects.all()
    return render(request, 'category_list.html', {'categories': categories})


def category_detail(request, category_id):
    category = get_object_or_404(Categorie, pk=category_id)
    produits = Produit.objects.filter(categorie=category)
    return render(request, 'category_detail.html', {'category': category, 'produits': produits})


def client_list(request):
    clients = Client.objects.all()
    return render(request, 'client_list.html', {'clients': clients})


def client_detail(request, client_id):
    client = get_object_or_404(Client, pk=client_id)
    commandes = client.commandes.all()
    return render(request, 'client_detail.html', {'client': client, 'commandes': commandes, 'client_id': client_id})


class ClientCreate(CreateView):
    model = Client
    form_class = ClientForm
    template_name = 'form.html'
    success_url = reverse_lazy('client_list')


class ClientUpdate(UpdateView):
    model = Client
    form_class = ClientForm
    template_name = 'form.html'
    success_url = reverse_lazy('client_list')


class ClientDelete(DeleteView):
    model = Client
    template_name = 'confirm_delete.html'
    success_url = reverse_lazy('client_list')


def order_list(request):
    orders = Commande.objects.select_related('client').all()
    return render(request, 'order_list.html', {'orders': orders})


def order_detail(request, order_id):
    order = get_object_or_404(Commande, pk=order_id)
    return render(request, 'order_detail.html', {'order': order, 'order_id': order_id})


def article_list(request):
    # Group ArticleCommande by the client who placed the commande
    articles = ArticleCommande.objects.select_related('produit', 'commande__client').order_by('commande__client__id')
    client_map = {}
    for a in articles:
        client = a.commande.client
        client_map.setdefault(client, []).append(a)

    # Build a list of groups for the template: [{'client': client, 'articles': [...]}, ...]
    client_articles = [{'client': c, 'articles': arts} for c, arts in client_map.items()]
    return render(request, 'tables.html', {'client_articles': client_articles})


def article_detail(request, article_id):
    article = get_object_or_404(ArticleCommande, pk=article_id)
    return render(request, 'article_detail.html', {'article': article, 'article_id': article_id})


class CategorieCreate(CreateView):
    model = Categorie
    form_class = CategorieForm
    template_name = 'form.html'
    success_url = reverse_lazy('category_list')


class CategorieUpdate(UpdateView):
    model = Categorie
    form_class = CategorieForm
    template_name = 'form.html'
    success_url = reverse_lazy('category_list')


class CategorieDelete(DeleteView):
    model = Categorie
    template_name = 'confirm_delete.html'
    success_url = reverse_lazy('category_list')


class ProduitCreate(CreateView):
    model = Produit
    form_class = ProduitForm
    template_name = 'form.html'
    success_url = reverse_lazy('product_list')


class ProduitUpdate(UpdateView):
    model = Produit
    form_class = ProduitForm
    template_name = 'form.html'
    success_url = reverse_lazy('product_list')


class ProduitDelete(DeleteView):
    model = Produit
    template_name = 'confirm_delete.html'
    success_url = reverse_lazy('product_list')


class CommandeCreate(CreateView):
    model = Commande
    form_class = CommandeForm
    template_name = 'form.html'
    success_url = reverse_lazy('order_list')

    # Override to support inline ArticleCommande formset
    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        ArticleFormSet = inlineformset_factory(Commande, ArticleCommande, fields=('produit', 'quantite'), extra=3, can_delete=True)
        if self.request.method == 'POST':
            data['formset'] = ArticleFormSet(self.request.POST)
        else:
            data['formset'] = ArticleFormSet()
        return data

    def form_valid(self, form):
        context = self.get_context_data()
        formset = context.get('formset')
        # Save commande first
        self.object = form.save(commit=False)
        # Temporarily set prix_total to 0; will compute after saving articles
        self.object.prix_total = 0
        self.object.save()
        if formset.is_valid():
            # Attach the commande instance to each article and save
            articles = formset.save(commit=False)
            total = 0
            for art in articles:
                art.commande = self.object
                # set prix from produit current price
                art.prix = art.produit.prix
                art.save()
                total += (art.prix or 0) * (art.quantite or 0)
            # handle deletes
            for deleted in formset.deleted_objects:
                deleted.delete()
            # update commande total
            self.object.prix_total = total
            self.object.save()
        else:
            # if formset invalid, delete the created commande to avoid orphan
            self.object.delete()
            return self.form_invalid(form)
        return redirect(self.get_success_url())


class CommandeUpdate(UpdateView):
    model = Commande
    form_class = CommandeForm
    template_name = 'form.html'
    success_url = reverse_lazy('order_list')


class CommandeDelete(DeleteView):
    model = Commande
    template_name = 'confirm_delete.html'
    success_url = reverse_lazy('order_list')


def register(request):
    return render(request, 'register.html')


def login(request):
    return render(request, 'login.html')


def forgot_password(request):
    return render(request, 'forgot_password.html')
