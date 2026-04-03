# Importations de Django pour la gestion des URLs
from django.urls import path  # Module pour définir les patterns d'URL
from . import views  # Importation des vues de l'application courante
from django.contrib.auth.views import LogoutView  # Vue intégrée de Django pour la déconnexion

# Liste des URLs de l'application
urlpatterns = [
    # Page d'accueil - Affiche la page principale du site
    path('', views.Home.as_view(), name='home'),
    
    # Gestion des produits
    path('products/', views.ProductList.as_view(), name='products'),  # Liste tous les produits disponibles
    path('products/<int:idprod>/', views.ProductDetail.as_view(), name='products_detail'),  # Affiche les détails d'un produit spécifique
    
    # Authentification
    path('login', views.Login.as_view(), name='Login'),  # Page de connexion utilisateur
    path('register', views.Register.as_view(), name='Register'),  # Page d'inscription des nouveaux utilisateurs
    path('logout/', LogoutView.as_view(next_page='home'), name='logout'),  # Déconnexion et redirection vers l'accueil
    
    # Pages utilitaires
    path('help', views.help.as_view(), name='help'),  # Page d'aide et support
    path('profile', views.profile, name='profile'),  # Gestion du profil utilisateur
    
    # Gestion du panier
    path('cart', views.cart, name='cart'),  # Affichage du panier d'achat
    path('checkout/', views.checkout, name='checkout'),  # Processus de paiement
    path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),  # Suppression d'un article du panier
    path('clear-cart/', views.clear_cart, name='clear_cart'),  # Vidage complet du panier
    path('update-cart/<int:item_id>/', views.update_cart, name='update_cart'),  # Mise à jour de la quantité d'un article
]