from django.urls import path
from .views import *

app_name = 'products_admin'

urlpatterns = [
    path('', dashboard, name='admin_dashboard'),

    # Products
    path('produits/', product_list, name='admin_product_list'),
    path('produits/add/', ProduitCreate.as_view(), name='admin_product_add'),
    path('produits/<int:pk>/edit/', ProduitUpdate.as_view(), name='admin_product_edit'),
    path('produits/<int:pk>/delete/', ProduitDelete.as_view(), name='admin_product_delete'),
    path('produits/<int:product_id>/', product_detail, name='admin_product_detail'),

    # Categories
    path('categories/', category_list, name='admin_category_list'),
    path('categories/add/', CategorieCreate.as_view(), name='admin_category_add'),
    path('categories/<int:pk>/edit/', CategorieUpdate.as_view(), name='admin_category_edit'),
    path('categories/<int:pk>/delete/', CategorieDelete.as_view(), name='admin_category_delete'),
    path('categories/<int:category_id>/', category_detail, name='admin_category_detail'),

    # Clients
    path('clients/', client_list, name='admin_client_list'),
    path('clients/add/', ClientCreate.as_view(), name='admin_client_add'),
    path('clients/<int:pk>/edit/', ClientUpdate.as_view(), name='admin_client_edit'),
    path('clients/<int:pk>/delete/', ClientDelete.as_view(), name='admin_client_delete'),
    path('clients/<int:client_id>/', client_detail, name='admin_client_detail'),

    # Commandes
    path('commandes/', order_list, name='admin_order_list'),
    path('commandes/add/', CommandeCreate.as_view(), name='admin_order_add'),
    path('commandes/<int:pk>/edit/', CommandeUpdate.as_view(), name='admin_order_edit'),
    path('commandes/<int:pk>/delete/', CommandeDelete.as_view(), name='admin_order_delete'),
    path('commandes/<int:order_id>/', order_detail, name='admin_order_detail'),

    # ArticleCommande
    path('articlecommande/', article_list, name='admin_article_list'),
    path('articlecommande/<int:article_id>/', article_detail, name='admin_article_detail'),

    # Auth pages (login/register/forgot) under admin too
    path('register/', register, name='admin_register'),
    path('login/', login, name='admin_login'),
    path('forgot-password/', forgot_password, name='admin_forgot_password'),
]
