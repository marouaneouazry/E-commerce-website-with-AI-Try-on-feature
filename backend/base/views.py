from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.http import HttpResponse, JsonResponse
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib import messages

from .models import *
from .forms import UserUpdateForm, UserProfileForm

import json
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import ProductSerializer


class Home(View):
    def get(self, request):
        return render(request, 'home.html', {})

class ProductList(View):
    def get(self, request):
        products = Product.objects.all()
        return render(request, 'ProductList.html', {'produits': products})

class ProductDetail(View):
    def get(self, request, idprod):
        product = get_object_or_404(Product, product_id=idprod)
        return render(request, 'ProductDetail.html', {'produits': product})
    
    def post(self, request, idprod):
        if not request.user.is_authenticated:
            return redirect('Login')
        product = get_object_or_404(Product, product_id=idprod)
        quantity = int(request.POST.get('quantity', 1))
        size = request.POST.get('size', 'M')
        cart_item, created = Cart.objects.get_or_create(
            user=request.user,
            product=product,
            defaults={'quantity': quantity, 'size': size}
        )
        if not created:
            cart_item.quantity += quantity
            cart_item.save()
        return redirect('cart')

class Login(View):
    def get(self, request):
        return render(request, 'Log_in.html', {})
    
    def post(self, request):
        email = request.POST.get('email')
        password = request.POST.get('password')
        remember = request.POST.get('remember')
        try:
            user = User.objects.get(email=email)
            user = authenticate(request, username=user.username, password=password)
            if user is not None:
                login(request, user)
                if not remember:
                    request.session.set_expiry(0)
                next_url = request.GET.get('next', 'home')
                return redirect(next_url)
            else:
                return render(request, 'Log_in.html', {'error': 'Mot de passe incorrect'})
        except User.DoesNotExist:
            return render(request, 'Log_in.html', {'error': 'Aucun compte associé à cette adresse email'})
        except Exception:
            return render(request, 'Log_in.html', {'error': 'Une erreur est survenue lors de la connexion'})

class Register(View):
    def get(self, request):
        return render(request, 'register.html', {})
    
    def post(self, request):
        try:
            full_name = request.POST.get('full_name')
            email = request.POST.get('email')
            password = request.POST.get('password')
            confirm_password = request.POST.get('confirm_password')
            address = request.POST.get('address')
            city = request.POST.get('city')
            postal_code = request.POST.get('postal_code')
            country = request.POST.get('country')
            phone = request.POST.get('phone')
            if password != confirm_password:
                return render(request, 'register.html', {'error': 'Les mots de passe ne correspondent pas'})
            if User.objects.filter(email=email).exists():
                return render(request, 'register.html', {'error': 'Cette adresse email est déjà utilisée'})
            username = email.split('@')[0]
            base_username = username
            counter = 1
            while User.objects.filter(username=username).exists():
                username = f"{base_username}{counter}"
                counter += 1
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=full_name
            )
            profile = UserProfile.objects.create(
                user=user,
                address=address,
                city=city,
                postal_code=postal_code,
                country=country,
                phone=phone
            )
            login(request, user)
            return redirect('home')
        except Exception:
            return render(request, 'register.html', {'error': 'Une erreur est survenue lors de l\'inscription'})

class help(View):
    def get(self, request):
        return render(request, 'help.html', {})

@login_required
def cart(request):
    cart_items = Cart.objects.filter(user=request.user)
    total_price = sum(item.get_total_price() for item in cart_items)
    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })

@login_required
def profile(request):
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = UserProfileForm(request.POST, instance=user_profile)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Votre profil a été mis à jour avec succès!')
            return redirect('profile')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = UserProfileForm(instance=user_profile)
    return render(request, 'profil.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })

@login_required
def checkout(request):
    cart_items = Cart.objects.filter(user=request.user)
    if not cart_items.exists():
        return redirect('cart')
    total_price  = sum(item.get_total_price() for item in cart_items)
    if request.method == 'POST':
        order = Order.objects.create(
            user=request.user,
            status='pending',
            total_price=total_price
        )
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price_at_purchase=item.product.price
            )
        cart_items.delete()
        return redirect('profile')
    return render(request, 'checkout.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })

@login_required
def remove_from_cart(request, item_id):
    if request.method == 'POST':
        try:
            cart_item = Cart.objects.get(id=item_id, user=request.user)
            cart_item.delete()
            return JsonResponse({'success': True})
        except Cart.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Item not found'})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

@login_required
def clear_cart(request):
    if request.method == 'POST':
        Cart.objects.filter(user=request.user).delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

@login_required
def update_cart(request, item_id):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            quantity = int(data.get('quantity', 1))
            cart_item = Cart.objects.get(id=item_id, user=request.user)
            if quantity <= 0:
                cart_item.delete()
                return JsonResponse({'success': True, 'deleted': True})
            elif quantity > 10:
                quantity = 10
            cart_item.quantity = quantity
            cart_item.save()
            return JsonResponse({'success': True, 'deleted': False})
        except Cart.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Item not found'})
        except json.JSONDecodeError:
            return JsonResponse({'success': False, 'error': 'Invalid JSON data'})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

@api_view(['GET'])
def product_list(request):
    query = request.query_params.get('search', '')
    products = Product.objects.filter(name__icontains=query)
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)
