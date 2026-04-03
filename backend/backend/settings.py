"""
Configuration Django pour le projet backend.

Généré par 'django-admin startproject' en utilisant Django 5.2.

Pour plus d'informations sur ce fichier, voir
https://docs.djangoproject.com/en/5.2/topics/settings/

Pour la liste complète des paramètres et leurs valeurs, voir
https://docs.djangoproject.com/en/5.2/ref/settings/
"""

import os
from pathlib import Path

# Chemins de base du projet - Définit le répertoire racine du projet
BASE_DIR = Path(__file__).resolve().parent.parent

# Paramètres de développement rapide - non adaptés à la production
# Voir https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# ATTENTION : gardez la clé secrète utilisée en production secrète !
# Cette clé est utilisée pour le chiffrement des sessions et autres données sensibles
SECRET_KEY = 'django-insecure-598szae097pxx!8x@_n#38@5hm571@&6p505x6&vp&izfshcs-'

# ATTENTION : ne pas exécuter avec debug activé en production !
# Le mode debug affiche des informations sensibles en cas d'erreur
DEBUG = True

# Liste des hôtes autorisés à servir l'application
ALLOWED_HOSTS = []

# Définition des applications installées dans le projet
INSTALLED_APPS = [
    'django.contrib.admin',  # Interface d'administration Django
    'django.contrib.auth',  # Système d'authentification
    'django.contrib.contenttypes',  # Framework de types de contenu
    'django.contrib.sessions',  # Framework de sessions
    'django.contrib.messages',  # Framework de messages
    'django.contrib.staticfiles',  # Gestion des fichiers statiques
    'base.apps.BaseConfig',  # Notre application principale
    'rest_framework',  # Framework pour les API REST
    'corsheaders',  # Gestion des en-têtes CORS
]

# Middleware (intergiciels) - Traitent les requêtes et réponses
MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',  # Gestion des CORS pour les requêtes cross-origin
    'django.middleware.security.SecurityMiddleware',  # Sécurité de base
    'django.contrib.sessions.middleware.SessionMiddleware',  # Gestion des sessions
    'django.middleware.common.CommonMiddleware',  # Fonctionnalités communes
    'django.middleware.csrf.CsrfViewMiddleware',  # Protection CSRF
    'django.contrib.auth.middleware.AuthenticationMiddleware',  # Authentification
    'django.contrib.messages.middleware.MessageMiddleware',  # Messages flash
    'django.middleware.clickjacking.XFrameOptionsMiddleware',  # Protection contre le clickjacking
]

# Configuration des URLs - Fichier principal des URLs
ROOT_URLCONF = 'backend.urls'

# Configuration des templates - Moteur de rendu des templates
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',  # Moteur de templates Django
        'DIRS': [],  # Dossiers supplémentaires pour les templates
        'APP_DIRS': True,  # Recherche des templates dans les dossiers des applications
        'OPTIONS': {
            'context_processors': [  # Processeurs de contexte pour les templates
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# Configuration WSGI - Point d'entrée pour les serveurs WSGI
WSGI_APPLICATION = 'backend.wsgi.application'

# Configuration de la base de données
DATABASES = { 
    'default': { 
        'ENGINE': 'django.db.backends.mysql',  # Utilisation de MySQL comme SGBD
        'NAME': 'DataBase',  # Nom de la base de données
        'USER': 'root',  # Utilisateur MySQL
        'PASSWORD': '',  # Mot de passe MySQL
        'HOST': 'localhost',  # Hôte de la base de données
        'PORT': '3306',  # Port MySQL par défaut
    } 
} 

# Validation des mots de passe - Règles de validation des mots de passe
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',  # Vérifie la similarité avec les attributs utilisateur
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',  # Vérifie la longueur minimale
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',  # Vérifie les mots de passe communs
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',  # Vérifie les mots de passe numériques
    },
]

# Internationalisation - Configuration de la langue et du fuseau horaire
LANGUAGE_CODE = 'en-us'  # Code de langue par défaut
TIME_ZONE = 'UTC'  # Fuseau horaire par défaut
USE_I18N = True  # Activation de l'internationalisation
USE_TZ = True  # Activation du support des fuseaux horaires

# Configuration des fichiers statiques
STATIC_URL = '/static/'  # URL pour accéder aux fichiers statiques
STATIC_ROOT = os.path.join(BASE_DIR, 'static/bootstrap')  # Dossier racine des fichiers statiques
MEDIA_URL = '/image/'  # URL pour accéder aux médias
MEDIA_ROOT = os.path.join(BASE_DIR, 'static/image')  # Dossier racine des médias
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static'),]  # Dossiers supplémentaires pour les fichiers statiques

# Type de champ de clé primaire par défaut
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Configuration des URLs de connexion
LOGIN_URL = 'Login'  # URL de la page de connexion
LOGIN_REDIRECT_URL = 'home'  # URL de redirection après connexion

# Configuration CORS - Autorise les requêtes cross-origin
CORS_ALLOW_ALL_ORIGINS = True
