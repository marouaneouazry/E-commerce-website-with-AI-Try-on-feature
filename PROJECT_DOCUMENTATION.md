# E-Commerce AI Project Documentation

## Project Setup and Development Process

### 1. Initial Project Setup

#### Environment Setup
1. **Create Project Directory**
   ```bash
   mkdir "PROJECT E-COMMERCE AI"
   cd "PROJECT E-COMMERCE AI"
   ```
   *Explanation:*
   - Creates a new directory for the project
   - Uses quotes to handle spaces in the directory name
   - Changes into the project directory for further setup

2. **Set Up Python Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
   *Explanation:*
   - Creates an isolated Python environment
   - Prevents conflicts with system packages
   - Activates the environment for project-specific package installation
   - Different activation commands for Unix/Linux vs Windows

3. **Install Required Packages**
   ```bash
   pip install django
   pip install pillow  # For image handling
   pip install django-crispy-forms  # For form styling
   pip freeze > requirements.txt
   ```
   *Explanation:*
   - Django: Main web framework
   - Pillow: Required for image processing
   - django-crispy-forms: Enhances form rendering
   - requirements.txt: Documents all dependencies

#### Django Project Creation
1. **Create Django Project**
   ```bash
   django-admin startproject backend
   cd backend
   ```
   *Explanation:*
   - Creates a new Django project named 'backend'
   - Generates initial project structure
   - Creates settings.py, urls.py, and wsgi.py
   - Sets up basic project configuration

2. **Create Base Application**
   ```bash
   python manage.py startapp base
   ```
   *Explanation:*
   - Creates the main application 'base'
   - Generates models.py, views.py, and admin.py
   - Sets up application structure
   - Prepares for feature implementation

3. **Configure Project Settings**
   ```python
   # settings.py
   INSTALLED_APPS = [
       'django.contrib.admin',
       'django.contrib.auth',
       'django.contrib.contenttypes',
       'django.contrib.sessions',
       'django.contrib.messages',
       'django.contrib.staticfiles',
       'base',  # Add the base app
   ]

   # Static files configuration
   STATIC_URL = '/static/'
   STATICFILES_DIRS = [
       os.path.join(BASE_DIR, 'static')
   ]

   # Media files configuration
   MEDIA_URL = '/media/'
   MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

   # Database configuration
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.mysql',
           'NAME': 'DataBase',
           'USER': 'root',
           'PASSWORD': '',
           'HOST': 'localhost',
           'PORT': '3306',
       }
   }

   # Template configuration
   TEMPLATES = [
       {
           'BACKEND': 'django.template.backends.django.DjangoTemplates',
           'DIRS': [os.path.join(BASE_DIR, 'templates')],
           'APP_DIRS': True,
           'OPTIONS': {
               'context_processors': [
                   'django.template.context_processors.debug',
                   'django.template.context_processors.request',
                   'django.contrib.auth.context_processors.auth',
                   'django.contrib.messages.context_processors.messages',
               ],
           },
       },
   ]
   ```
   *Explanation:*
   - Adds base app to INSTALLED_APPS
   - Configures static and media file handling
   - Sets up mysql database
   - Configures template directories
   - Enables necessary Django features

### 2. Project Structure Development

#### Directory Structure Creation
1. **Create Required Directories**
   ```bash
   mkdir -p backend/base/templates
   mkdir -p backend/base/static/css
   mkdir -p backend/base/static/images
   mkdir -p Diagrams
   ```
   *Explanation:*
   - templates/: Contains HTML templates
   - static/css/: CSS stylesheets
   - static/images/: Image assets
   - Diagrams/: Project documentation diagrams

2. **Set Up Template Structure**
   ```html
   <!-- base.html -->
   {% load static %}
   <!DOCTYPE html>
   <html lang="fr">
   <head>
       <meta charset="UTF-8">
       <meta name="viewport" content="width=device-width, initial-scale=1.0">
       <title>{% block title %}Le Magasin du Futur{% endblock %}</title>
       <link rel="stylesheet" href="{% static 'css/style.css' %}">
   </head>
   <body>
       <header>
           <!-- Navigation -->
       </header>
       <main>
           {% block content %}
           {% endblock %}
       </main>
       <footer>
           <!-- Footer content -->
       </footer>
   </body>
   </html>
   ```
   *Explanation:*
   - Creates base template for inheritance
   - Sets up static file loading
   - Defines block structure
   - Implements responsive design

#### Database Design
1. **Create Models**
   ```python
   # models.py
   from django.db import models
   from django.contrib.auth.models import User

   class Category(models.Model):
       category_id = models.AutoField(primary_key=True)
       name = models.CharField(max_length=200)
       description = models.TextField()
       gender = models.CharField(max_length=50)

       def __str__(self):
           return self.name

   class Product(models.Model):
       product_id = models.AutoField(primary_key=True)
       name = models.CharField(max_length=200)
       description = models.TextField()
       price = models.DecimalField(max_digits=10, decimal_places=2)
       image = models.ImageField(upload_to='products/')
       category = models.ForeignKey(Category, on_delete=models.CASCADE)
       stock = models.IntegerField(default=0)

       def __str__(self):
           return self.name
   ```
   *Explanation:*
   - Defines database models
   - Sets up relationships
   - Implements model methods
   - Configures field types

2. **Generate and Apply Migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
   *Explanation:*
   - Creates migration files
   - Applies database changes
   - Sets up initial schema
   - Creates necessary tables

### 3. Frontend Development

#### Template Development
1. **Base Template Implementation**
   ```html
   <!-- base.html -->
   <nav class="navbar">
       <div class="nav-brand">
           <a href="{% url 'home' %}">Le Magasin du Futur</a>
       </div>
       <div class="nav-links">
           <a href="{% url 'products' %}">Products</a>
           <a href="{% url 'cart' %}">Cart</a>
           {% if user.is_authenticated %}
               <a href="{% url 'profile' %}">Profile</a>
               <a href="{% url 'logout' %}">Logout</a>
           {% else %}
               <a href="{% url 'login' %}">Login</a>
               <a href="{% url 'register' %}">Register</a>
           {% endif %}
       </div>
   </nav>
   ```
   *Explanation:*
   - Implements navigation
   - Handles authentication state
   - Uses URL template tags
   - Provides user feedback

2. **Page Templates**
   ```html
   <!-- home.html -->
   {% extends 'base.html' %}
   {% block content %}
   <div class="hero-section">
       <h1>Welcome to Le Magasin du Futur</h1>
       <p>Discover our AI-powered shopping experience</p>
   </div>
   <div class="featured-products">
       {% for product in featured_products %}
           <div class="product-card">
               <img src="{{ product.image.url }}" alt="{{ product.name }}">
               <h3>{{ product.name }}</h3>
               <p>{{ product.price }}</p>
               <a href="{% url 'product_detail' product.id %}" class="btn">View Details</a>
           </div>
       {% endfor %}
   </div>
   {% endblock %}
   ```
   *Explanation:*
   - Extends base template
   - Implements page-specific content
   - Uses template inheritance
   - Handles dynamic content

#### Static Files
1. **CSS Development**
   ```css
   /* style.css */
   :root {
       --primary-color: #9c27b0;
       --secondary-color: #00bcd4;
       --background-color: #1a1a2e;
       --text-color: #ffffff;
   }

   body {
       background: var(--background-color);
       color: var(--text-color);
       font-family: 'Orbitron', sans-serif;
   }

   .navbar {
       background: rgba(0, 0, 0, 0.8);
       backdrop-filter: blur(10px);
       padding: 1rem;
   }

   .product-card {
       background: rgba(255, 255, 255, 0.1);
       border-radius: 10px;
       padding: 1rem;
       transition: transform 0.3s ease;
   }

   .product-card:hover {
       transform: translateY(-5px);
   }
   ```
   *Explanation:*
   - Defines color scheme
   - Implements responsive design
   - Adds animations
   - Uses modern CSS features

2. **JavaScript Integration**
   ```javascript
   // cart.js
   function updateCart(itemId, quantity) {
       fetch('/update-cart/', {
           method: 'POST',
           headers: {
               'Content-Type': 'application/json',
               'X-CSRFToken': getCookie('csrftoken')
           },
           body: JSON.stringify({
               item_id: itemId,
               quantity: quantity
           })
       })
       .then(response => response.json())
       .then(data => {
           if (data.success) {
               updateCartUI(data);
           }
       });
   }

   function updateCartUI(data) {
       document.getElementById('cart-total').textContent = data.total;
       document.getElementById('cart-count').textContent = data.count;
   }
   ```
   *Explanation:*
   - Implements cart functionality
   - Handles AJAX requests
   - Updates UI dynamically
   - Manages user interactions

### 4. Backend Implementation

#### Views and URLs
1. **URL Configuration**
   ```python
   # urls.py
   from django.urls import path
   from . import views

   urlpatterns = [
       path('', views.Home.as_view(), name='home'),
       path('products/', views.ProductList.as_view(), name='products'),
       path('product/<int:pk>/', views.ProductDetail.as_view(), name='product_detail'),
       path('cart/', views.cart, name='cart'),
       path('checkout/', views.checkout, name='checkout'),
       path('profile/', views.profile, name='profile'),
   ]
   ```
   *Explanation:*
   - Defines URL patterns
   - Maps URLs to views
   - Uses named URLs
   - Implements URL parameters

2. **View Implementation**
   ```python
   # views.py
   from django.views import View
   from django.shortcuts import render, redirect
   from .models import Product, Cart

   class ProductList(View):
       def get(self, request):
           products = Product.objects.all()
           return render(request, 'ProductList.html', {
               'products': products
           })

   @login_required
   def cart(request):
       cart_items = Cart.objects.filter(user=request.user)
       total = sum(item.get_total() for item in cart_items)
       return render(request, 'cart.html', {
           'cart_items': cart_items,
           'total': total
       })
   ```
   *Explanation:*
   - Implements class-based views
   - Handles HTTP methods
   - Manages user authentication
   - Processes form data

### 5. AI Integration

#### Image Processing
1. **Setup Image Handling**
   - Configure image upload
   - Implement image processing
   - Set up storage system

2. **AI Features**
   - Implement image analysis
   - Add product recommendations
   - Create style matching

### 6. Testing and Documentation

#### Testing Implementation
1. **Unit Tests**
   - Model tests
   - View tests
   - Form tests
   - Integration tests

2. **Documentation**
   - Create user documentation
   - Add API documentation
   - Document database schema
   - Create deployment guide

### 7. Deployment Preparation

#### Security Measures
1. **Security Implementation**
   - Add CSRF protection
   - Implement XSS prevention
   - Set up secure authentication
   - Configure secure headers

2. **Performance Optimization**
   - Optimize database queries
   - Implement caching
   - Minify static files
   - Configure compression

### 8. Current Project State

#### Completed Features
1. **User Management**
   - Registration system
   - Login functionality
   - Profile management
   - Password reset

2. **Product Management**
   - Product listing
   - Category system
   - Stock management
   - Image handling

3. **Shopping Features**
   - Shopping cart
   - Checkout process
   - Order management
   - Payment integration

4. **AI Features**
   - Image upload
   - Style analysis
   - Product recommendations

#### In Progress
1. **Enhancements**
   - Advanced AI features
   - Performance optimization
   - Additional payment methods
   - Enhanced user experience

2. **Documentation**
   - API documentation
   - User guides
   - Deployment documentation
   - Maintenance procedures

### 9. Next Steps

#### Immediate Tasks
1. **Feature Completion**
   - Finish AI integration
   - Complete payment system
   - Enhance user interface
   - Add analytics

2. **Testing**
   - Comprehensive testing
   - Performance testing
   - Security testing
   - User acceptance testing

#### Future Development
1. **Planned Features**
   - Advanced AI capabilities
   - Mobile application
   - Additional payment methods
   - Enhanced analytics

2. **Infrastructure**
   - Production deployment
   - Monitoring setup
   - Backup system
   - Scaling preparation

## Project Overview
This is a comprehensive E-Commerce platform with AI integration, built using Django for the backend. The project implements a full-featured online shopping system with user authentication, product management, shopping cart functionality, order processing, and AI-powered features.

## Project Structure

### 1. Backend (`/backend`)
The backend is built using Django and contains the following components:

#### Core Application (`/backend/base/`)
- `models.py` - Database models defining the data structure
- `views.py` - View logic and request handling
- `forms.py` - Form definitions for data input
- `urls.py` - URL routing configuration
- `admin.py` - Admin interface configuration
- `templates/` - HTML templates for the frontend
- `static/` - Static files (CSS, JavaScript, images)
- `migrations/` - Database migration files

#### Main Project Configuration (`/backend/backend/`)
- Django project settings and configuration
- URL routing at project level
- WSGI/ASGI configuration

### 2. Diagrams (`/Diagrams`)
Comprehensive visual documentation through various diagrams:
- `user case.png` - User case diagrams showing system interactions
- `class.png` - Class diagrams showing system architecture
- `log in register.png` - Authentication flow diagrams
- `browse.png` - Product browsing flow
- `ai image.png` - AI integration diagrams
- `place order.png` - Order placement process
- `payment checkout.png` - Payment and checkout flow
- `shipping.png` - Shipping process diagrams

### 3. Virtual Environment (`/venv`)
Contains the Python virtual environment with all project dependencies.

## Detailed System Architecture

### Database Models

#### User Management
1. **User Model** (Django's built-in)
   - Username
   - Email
   - Password
   - First/Last name

2. **UserProfile Model**
   - One-to-one relationship with User
   - Address
   - City
   - Postal code
   - Country
   - Phone number

#### Product Management
1. **Category Model**
   - Category ID
   - Name
   - Description
   - Gender classification

2. **Product Model**
   - Product ID
   - Stock reference
   - Name
   - Description
   - Price
   - Image
   - Size options

3. **Stock Model**
   - Stock ID
   - Quantity
   - Location

4. **ProductCategory Model**
   - Many-to-many relationship between Product and Category

#### Shopping Cart
1. **Cart Model**
   - User reference
   - Product reference
   - Quantity
   - Size selection
   - Creation timestamp
   - Total price calculation

#### Order Processing
1. **Order Model**
   - Order ID
   - User reference
   - Status
   - Total price
   - Creation/Update timestamps

2. **OrderItem Model**
   - Order reference
   - Product reference
   - Quantity
   - Price at purchase

3. **Shipping Model**
   - Shipping ID
   - Order reference
   - Address details
   - Shipping method
   - Tracking number
   - Shipping cost

4. **Payment Model**
   - Payment ID
   - Order reference
   - Payment method
   - Payment status
   - Amount
   - Payment date

5. **Invoice Model**
   - Invoice ID
   - Order reference
   - Issue date
   - Total amount
   - Tax amount
   - Shipping cost
   - Status

#### Reviews and Ratings
1. **Rating Model**
   - Rating ID
   - Product reference
   - User reference
   - Value (1-5 stars)
   - Comment
   - Creation timestamp

#### AI Integration
1. **AllImage Model**
   - Image ID
   - User reference
   - Uploaded image
   - Creation timestamp

### Key Features Implementation

#### 1. User Authentication
- Login with email/password
- Registration with full profile creation
- Remember me functionality
- Profile management
- Form validation and error handling

#### 2. Product Management
- Product listing
- Detailed product view
- Category-based organization
- Stock tracking
- Image handling

#### 3. Shopping Cart
- Add/remove items
- Quantity adjustment
- Size selection
- Price calculation
- Cart persistence

#### 4. Order Processing
- Checkout process
- Order creation
- Payment integration
- Shipping information
- Invoice generation

#### 5. User Interface
- Responsive design
- Form validation
- Error handling
- Success messages
- Navigation structure

## Technical Implementation Details

### Views and Controllers
1. **Home View**
   - Landing page rendering

2. **Product Views**
   - Product listing
   - Product detail view
   - Add to cart functionality

3. **Authentication Views**
   - Login with email/password
   - Registration with profile creation
   - Profile management

4. **Cart Views**
   - Cart display
   - Add/remove items
   - Update quantities
   - Clear cart

5. **Checkout Views**
   - Order processing
   - Payment handling
   - Shipping information

### Form Handling
1. **User Forms**
   - Profile update
   - User information update

2. **Product Forms**
   - Product management
   - Image upload

### Security Features
- Login required decorators
- Form validation
- CSRF protection
- Secure password handling
- Session management

## Development Setup

### Prerequisites
1. Python 3.x
2. Django
3. Virtual environment
4. Database (SQLite)

### Installation Steps
1. Clone the repository
2. Create and activate virtual environment
3. Install dependencies
4. Run migrations
5. Start development server

### Database Setup
1. SQLite database configuration
2. Migration management
3. Initial data loading

## Testing
- Unit tests
- Integration tests
- Form validation tests
- View tests

## Deployment Considerations
1. Production settings
2. Static files handling
3. Database configuration
4. Security measures
5. Performance optimization

## Future Enhancements
1. Advanced AI features
2. Payment gateway integration
3. Email notifications
4. Order tracking
5. Admin dashboard
6. Analytics integration

## Frontend Implementation

### Template Structure

#### Base Template (`base.html`)
- Modern, responsive design with cyberpunk theme
- Dynamic navigation system
- Search functionality
- User authentication status display
- Responsive grid system
- Custom animations and effects

##### Key Features
1. **Navigation**
   - Dynamic menu system
   - Dropdown menus
   - User profile access
   - Cart status
   - Search bar

2. **Styling**
   - Custom CSS animations
   - Gradient backgrounds
   - Particle effects
   - Glowing elements
   - Responsive design
   - Mobile-friendly layout

3. **Interactive Elements**
   - Hover effects
   - Transition animations
   - Loading states
   - Form validations
   - Dynamic content updates

### Page Templates

#### 1. Home Page (`home.html`)
- Featured products display
- Category navigation
- Special offers section
- User welcome message
- Quick access to popular items

#### 2. Product Pages
- **Product List** (`ProductList.html`)
  - Grid/List view options
  - Filtering system
  - Sorting options
  - Pagination
  - Quick view functionality

- **Product Detail** (`ProductDetail.html`)
  - Image gallery
  - Size selection
  - Quantity picker
  - Add to cart functionality
  - Related products
  - Reviews section

#### 3. User Account Pages
- **Login** (`Log_in.html`)
  - Email/password authentication
  - Remember me option
  - Password recovery
  - Social login options

- **Registration** (`register.html`)
  - Form validation
  - Profile creation
  - Terms acceptance
  - Email verification

- **Profile** (`profil.html`)
  - Personal information
  - Order history
  - Address management
  - Password change
  - Account settings

#### 4. Shopping Cart (`cart.html`)
- Product list
- Quantity adjustment
- Price calculation
- Size modification
- Remove items
- Proceed to checkout

#### 5. Checkout (`checkout.html`)
- Address selection
- Payment method
- Order summary
- Shipping options
- Confirmation process

#### 6. Help Page (`help.html`)
- FAQ section
- Contact information
- Support options
- User guides

### Styling and Design

#### Color Scheme
- Primary: Cyberpunk-inspired gradients
- Secondary: Neon accents
- Background: Dark theme with particle effects
- Text: High contrast for readability

#### Typography
- Primary Font: Orbitron (for headings)
- Secondary Font: System default (for body text)
- Responsive font sizing
- Custom text effects

#### Animations
1. **Background Effects**
   - Particle system
   - Gradient rotation
   - Grid overlay
   - Glow effects

2. **Interactive Elements**
   - Hover transitions
   - Click animations
   - Loading states
   - Form feedback

3. **Page Transitions**
   - Smooth scrolling
   - Fade effects
   - Slide transitions
   - Loading indicators

### Responsive Design

#### Breakpoints
- Mobile: < 480px
- Tablet: 481px - 768px
- Desktop: > 768px

#### Mobile Features
- Collapsible navigation
- Touch-friendly buttons
- Optimized images
- Simplified layouts

#### Tablet Features
- Hybrid navigation
- Optimized grids
- Touch-friendly elements
- Balanced layouts

#### Desktop Features
- Full navigation
- Advanced animations
- Hover effects
- Multi-column layouts

### JavaScript Integration

#### Core Functionality
1. **Cart Management**
   - Dynamic updates
   - Quantity changes
   - Price calculations
   - Size modifications

2. **Form Handling**
   - Real-time validation
   - AJAX submissions
   - Error handling
   - Success feedback

3. **Product Interactions**
   - Image gallery
   - Size selection
   - Quick view
   - Add to cart

4. **User Interface**
   - Dynamic menus
   - Search functionality
   - Notifications
   - Loading states

### Performance Optimization

#### Image Optimization
- Lazy loading
- Responsive images
- WebP format support
- Compression techniques

#### Code Optimization
- Minified CSS/JS
- Deferred loading
- Code splitting
- Cache management

#### Loading Performance
- Critical CSS
- Preloading
- Resource hints
- Bundle optimization

## Additional Features

### AI Integration Details

#### Image Processing
- User image upload
- AI analysis
- Style recommendations
- Product matching

#### Personalization
- User behavior analysis
- Product recommendations
- Customized experience
- Dynamic content

### Security Implementation

#### Frontend Security
- CSRF protection
- XSS prevention
- Input sanitization
- Secure forms

#### Authentication
- Session management
- Token handling
- Password hashing
- Secure cookies

### Error Handling

#### User Feedback
- Form validation
- Error messages
- Success notifications
- Loading states

#### System Errors
- Error logging
- User notifications
- Fallback options
- Recovery procedures

## Development Guidelines

### Code Standards
1. **HTML**
   - Semantic markup
   - Accessibility
   - SEO optimization
   - Clean structure

2. **CSS**
   - BEM methodology
   - Responsive design
   - Performance
   - Maintainability

3. **JavaScript**
   - ES6+ standards
   - Modular code
   - Error handling
   - Performance

### Testing Strategy

#### Frontend Testing
- Unit tests
- Integration tests
- UI tests
- Performance tests

#### Browser Compatibility
- Cross-browser testing
- Mobile testing
- Responsive testing
- Feature detection

### Deployment Process

#### Frontend Deployment
- Asset compilation
- Minification
- Cache busting
- CDN integration

#### Monitoring
- Error tracking
- Performance monitoring
- User analytics
- Security scanning

## Future Roadmap

### Planned Features
1. **Enhanced AI**
   - Advanced recommendations
   - Visual search
   - Chatbot integration
   - Voice commands

2. **UI/UX Improvements**
   - AR/VR integration
   - 3D product views
   - Advanced animations
   - Custom themes

3. **Performance**
   - PWA implementation
   - Advanced caching
   - Load optimization
   - Real-time updates

4. **Security**
   - Advanced encryption
   - Biometric auth
   - Fraud detection
   - Compliance updates

## Database Schema

### Core Tables

#### 1. User Management
##### User (Django's built-in)
```sql
CREATE TABLE auth_user (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    password VARCHAR(128) NOT NULL,
    last_login DATETIME,
    is_superuser BOOLEAN NOT NULL,
    username VARCHAR(150) UNIQUE NOT NULL,
    first_name VARCHAR(150) NOT NULL,
    last_name VARCHAR(150) NOT NULL,
    email VARCHAR(254) UNIQUE NOT NULL,
    is_staff BOOLEAN NOT NULL,
    is_active BOOLEAN NOT NULL,
    date_joined DATETIME NOT NULL
);
```

##### UserProfile
```sql
CREATE TABLE base_userprofile (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER UNIQUE NOT NULL,
    address VARCHAR(255),
    city VARCHAR(100),
    postal_code VARCHAR(20),
    country VARCHAR(100),
    phone VARCHAR(20),
    FOREIGN KEY (user_id) REFERENCES auth_user(id) ON DELETE CASCADE
);
```

#### 2. Product Management
##### Category
```sql
CREATE TABLE base_category (
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(200) NOT NULL,
    description TEXT NOT NULL,
    gender VARCHAR(50) NOT NULL
);
```

##### Stock
```sql
CREATE TABLE base_stock (
    stock_id INTEGER PRIMARY KEY AUTOINCREMENT,
    quantity INTEGER NOT NULL,
    location VARCHAR(255) NOT NULL
);
```

##### Product
```sql
CREATE TABLE base_product (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    stock_id INTEGER,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL,
    image VARCHAR(100),
    size VARCHAR(100) NOT NULL,
    FOREIGN KEY (stock_id) REFERENCES base_stock(stock_id) ON DELETE SET NULL
);
```

##### ProductCategory (Many-to-Many)
```sql
CREATE TABLE base_productcategory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    category_id INTEGER NOT NULL,
    FOREIGN KEY (product_id) REFERENCES base_product(product_id) ON DELETE CASCADE,
    FOREIGN KEY (category_id) REFERENCES base_category(category_id) ON DELETE CASCADE,
    UNIQUE(product_id, category_id)
);
```

#### 3. Shopping Cart
##### Cart
```sql
CREATE TABLE base_cart (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL DEFAULT 1,
    size VARCHAR(10) NOT NULL DEFAULT 'M',
    created_at DATETIME NOT NULL,
    FOREIGN KEY (user_id) REFERENCES auth_user(id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES base_product(product_id) ON DELETE CASCADE
);
```

#### 4. Order Processing
##### Order
```sql
CREATE TABLE base_order (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    status VARCHAR(50) NOT NULL,
    total_price DECIMAL(10,2) NOT NULL,
    created_at DATETIME NOT NULL,
    updated_at DATETIME NOT NULL,
    FOREIGN KEY (user_id) REFERENCES auth_user(id) ON DELETE SET NULL
);
```

##### OrderItem
```sql
CREATE TABLE base_orderitem (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    price_at_purchase DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES base_order(order_id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES base_product(product_id) ON DELETE CASCADE
);
```

##### Shipping
```sql
CREATE TABLE base_shipping (
    shipping_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER UNIQUE NOT NULL,
    address VARCHAR(255) NOT NULL,
    city VARCHAR(100) NOT NULL,
    zipcode VARCHAR(20) NOT NULL,
    country VARCHAR(100) NOT NULL,
    shipping_method VARCHAR(100) NOT NULL,
    tracking_number VARCHAR(100) NOT NULL,
    shipping_cost DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES base_order(order_id) ON DELETE CASCADE
);
```

##### Payment
```sql
CREATE TABLE base_payment (
    payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER UNIQUE NOT NULL,
    payment_method VARCHAR(50) NOT NULL,
    payment_status VARCHAR(50) NOT NULL,
    payment_amount DECIMAL(10,2) NOT NULL,
    payment_date DATETIME NOT NULL,
    FOREIGN KEY (order_id) REFERENCES base_order(order_id) ON DELETE CASCADE
);
```

##### Invoice
```sql
CREATE TABLE base_invoice (
    invoice_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER UNIQUE NOT NULL,
    issue_date DATETIME NOT NULL,
    total_amount DECIMAL(10,2) NOT NULL,
    tax_amount DECIMAL(10,2) NOT NULL,
    shipping_cost DECIMAL(10,2) NOT NULL,
    status VARCHAR(50) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES base_order(order_id) ON DELETE CASCADE
);
```

#### 5. Reviews and Ratings
##### Rating
```sql
CREATE TABLE base_rating (
    rating_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    value INTEGER NOT NULL,
    comment TEXT,
    created_at DATETIME NOT NULL,
    FOREIGN KEY (product_id) REFERENCES base_product(product_id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES auth_user(id) ON DELETE CASCADE
);
```

#### 6. AI Integration
##### AllImage
```sql
CREATE TABLE base_allimage (
    image_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    uploaded_image VARCHAR(100),
    created_at DATETIME NOT NULL,
    FOREIGN KEY (user_id) REFERENCES auth_user(id) ON DELETE CASCADE
);
```

### Database Relationships

#### One-to-One Relationships
1. User ↔ UserProfile
   - One user has one profile
   - Profile belongs to one user

2. Order ↔ Shipping
   - One order has one shipping record
   - Shipping record belongs to one order

3. Order ↔ Payment
   - One order has one payment record
   - Payment record belongs to one order

4. Order ↔ Invoice
   - One order has one invoice
   - Invoice belongs to one order

#### One-to-Many Relationships
1. User → Orders
   - One user can have many orders
   - Order belongs to one user

2. User → Cart Items
   - One user can have many cart items
   - Cart item belongs to one user

3. Product → Cart Items
   - One product can be in many carts
   - Cart item references one product

4. Product → Order Items
   - One product can be in many orders
   - Order item references one product

5. Order → Order Items
   - One order can have many items
   - Order item belongs to one order

#### Many-to-Many Relationships
1. Product ↔ Category
   - One product can belong to many categories
   - One category can have many products
   - Implemented through ProductCategory junction table

### Indexes and Constraints

#### Primary Keys
- All tables have auto-incrementing primary keys
- Named with `_id` suffix for consistency

#### Foreign Keys
- All relationships are enforced with foreign key constraints
- ON DELETE CASCADE for dependent records
- ON DELETE SET NULL for optional relationships

#### Unique Constraints
1. User
   - username
   - email

2. UserProfile
   - user_id

3. ProductCategory
   - (product_id, category_id)

4. Shipping
   - order_id

5. Payment
   - order_id

6. Invoice
   - order_id

### Data Types and Validation

#### Text Fields
- VARCHAR(255) for addresses
- VARCHAR(100) for names and locations
- VARCHAR(50) for status and methods
- VARCHAR(20) for postal codes and phone numbers
- TEXT for descriptions and comments

#### Numeric Fields
- DECIMAL(10,2) for prices and costs
- INTEGER for quantities and IDs
- PositiveIntegerField for quantities
- PositiveSmallIntegerField for ratings

#### Date/Time Fields
- DATETIME for timestamps
- Auto-generated for created_at
- Auto-updated for updated_at

#### Boolean Fields
- is_superuser
- is_staff
- is_active

### Database Operations

#### Common Queries
1. **User Authentication**
   ```python
   User.objects.get(email=email)
   User.objects.filter(username=username).exists()
   ```

2. **Product Management**
   ```python
   Product.objects.filter(category__name=category_name)
   Product.objects.filter(price__range=(min_price, max_price))
   ```

3. **Cart Operations**
   ```python
   Cart.objects.filter(user=user).select_related('product')
   Cart.objects.filter(user=user).aggregate(total=Sum('quantity'))
   ```

4. **Order Processing**
   ```python
   Order.objects.filter(user=user).prefetch_related('order_items')
   Order.objects.filter(status='pending').select_related('shipping', 'payment')
   ```

#### Performance Optimizations
1. **Indexing**
   - Foreign key fields
   - Frequently searched fields
   - Unique constraint fields

2. **Query Optimization**
   - select_related() for foreign keys
   - prefetch_related() for many-to-many
   - filter() before annotate()
   - values() for specific fields

3. **Caching**
   - Category lists
   - Product details
   - User sessions
   - Cart contents

### Database Maintenance

#### Backup Strategy
1. **Regular Backups**
   - Daily full backups
   - Hourly incremental backups
   - Transaction logs

2. **Recovery Procedures**
   - Point-in-time recovery
   - Data consistency checks
   - Backup verification

#### Monitoring
1. **Performance Metrics**
   - Query execution time
   - Connection pool usage
   - Index usage
   - Table sizes

2. **Health Checks**
   - Connection status
   - Replication lag
   - Error rates
   - Resource usage

---
*Note: This documentation is based on the current project structure and implementation. It should be updated as the project evolves.* 