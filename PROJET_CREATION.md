# Guide de Création du Projet E-Commerce

## 1. Configuration Initiale de l'Environnement

### 1.1 Prérequis
- Python 3.x installé
- pip (gestionnaire de paquets Python)
- MySQL installé et configuré
- Git pour le contrôle de version

### 1.2 Création de l'Environnement Virtuel
```bash
# Création du dossier du projet
mkdir PROJET_E-COMMERCE_AI
cd PROJET_E-COMMERCE_AI

# Création de l'environnement virtuel
python -m venv venv

# Activation de l'environnement virtuel
# Sur Windows :
venv\Scripts\activate
# Sur Linux/Mac :
source venv/bin/activate
```

## 2. Installation des Dépendances

### 2.1 Création du fichier requirements.txt
```bash
# Installation des packages nécessaires
pip install django
pip install djangorestframework
pip install django-cors-headers
pip install mysqlclient
pip install Pillow

# Sauvegarde des dépendances
pip freeze > requirements.txt
```

## 3. Création du Projet Django

### 3.1 Initialisation du Projet
```bash
# Création du projet Django
django-admin startproject backend

# Création de l'application principale
cd backend
python manage.py startapp base
```

### 3.2 Configuration Initiale
1. Ajout de l'application 'base' dans INSTALLED_APPS (settings.py)
2. Configuration de la base de données MySQL
3. Configuration des fichiers statiques et médias

## 4. Structure de la Base de Données

### 4.1 Création des Modèles (models.py)
1. Définition des modèles principaux :
   - User (utilisateur Django)
   - Product (produits)
   - Category (catégories)
   - Cart (panier)
   - Order (commandes)
   - etc.

### 4.2 Migrations
```bash
# Création des migrations
python manage.py makemigrations

# Application des migrations
python manage.py migrate
```

## 5. Création des Formulaires

### 5.1 Formulaires Implémentés
Dans ce projet, nous avons implémenté deux formulaires principaux pour la gestion du profil utilisateur :

1. **UserForm** - Pour les informations de base de l'utilisateur
   ```python
   class UserForm(forms.ModelForm):
       class Meta:
           model = User
           fields = ['first_name', 'last_name', 'email']
           widgets = {
               'first_name': forms.TextInput(attrs={'class': 'form-control'}),
               'last_name': forms.TextInput(attrs={'class': 'form-control'}),
               'email': forms.EmailInput(attrs={'class': 'form-control'}),
           }
   ```
   Ce formulaire permet de :
   - Modifier le prénom de l'utilisateur
   - Modifier le nom de l'utilisateur
   - Mettre à jour l'adresse email
   - Utilise Bootstrap pour le style (classe 'form-control')

2. **UserProfileForm** - Pour les informations de profil supplémentaires
   ```python
   class UserProfileForm(forms.ModelForm):
       class Meta:
           model = UserProfile
           fields = ['address', 'city', 'postal_code', 'country', 'phone']
           widgets = {
               'address': forms.TextInput(attrs={'class': 'form-control'}),
               'city': forms.TextInput(attrs={'class': 'form-control'}),
               'postal_code': forms.TextInput(attrs={'class': 'form-control'}),
               'country': forms.TextInput(attrs={'class': 'form-control'}),
               'phone': forms.TextInput(attrs={'class': 'form-control'}),
           }
   ```
   Ce formulaire permet de :
   - Gérer l'adresse de livraison
   - Spécifier la ville
   - Définir le code postal
   - Choisir le pays
   - Enregistrer le numéro de téléphone

### 5.2 Utilisation dans les Vues
Ces formulaires sont utilisés dans la vue `profile` :
```python
@login_required
def profile(request):
    # Récupération ou création du profil utilisateur
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        # Création des formulaires avec les données POST
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = UserProfileForm(request.POST, instance=user_profile)
        
        # Validation et sauvegarde des formulaires
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Votre profil a été mis à jour avec succès!')
            return redirect('profile')
    else:
        # Création des formulaires avec les données existantes
        user_form = UserUpdateForm(instance=request.user)
        profile_form = UserProfileForm(instance=user_profile)
    
    return render(request, 'profil.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })
```

### 5.3 Intégration dans le Template
Les formulaires sont affichés dans le template `profil.html` :
```html
<form method="POST">
    {% csrf_token %}
    <div class="form-group">
        {{ user_form.as_p }}
    </div>
    <div class="form-group">
        {{ profile_form.as_p }}
    </div>
    <button type="submit" class="btn btn-primary">Mettre à jour le profil</button>
</form>
```

### 5.4 Points Importants
1. **Sécurité**
   - Les formulaires sont protégés par le token CSRF
   - L'accès est restreint aux utilisateurs connectés (@login_required)
   - Les données sont validées avant la sauvegarde

2. **UX/UI**
   - Utilisation de Bootstrap pour un design cohérent
   - Messages de succès après la mise à jour
   - Redirection après la soumission

3. **Fonctionnalités**
   - Mise à jour simultanée des informations utilisateur et profil
   - Création automatique du profil si inexistant
   - Gestion des erreurs de validation

## 6. Développement des Fonctionnalités

### 6.1 Système d'Authentification
1. Création des vues de connexion/inscription
2. Configuration des URLs
3. Création des templates HTML

### 6.2 Gestion des Produits
1. Création des vues pour :
   - Liste des produits
   - Détails des produits
   - Recherche de produits
2. Implémentation du panier d'achat

### 6.3 Système de Commande
1. Création du processus de commande
2. Gestion des paiements
3. Système de suivi des commandes

## 7. Interface Utilisateur

### 7.1 Templates
1. Création des templates de base
2. Implémentation du design responsive
3. Intégration de Bootstrap

### 7.2 Assets Statiques
1. Organisation des fichiers CSS
2. Gestion des images
3. Intégration des scripts JavaScript

## 8. API REST

### 8.1 Configuration
1. Installation de Django REST Framework
2. Configuration des sérialiseurs
3. Création des endpoints API

### 8.2 Endpoints Principaux
- /api/products/
- /api/categories/
- /api/orders/
- etc.

