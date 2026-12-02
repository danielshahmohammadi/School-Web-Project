"""
URL configuration for vshop project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('product_list/', views.product_list, name='product-list'),
    path('contanct_use/', views.contanct_use, name='contact-use'),
    path('contact/', views.contanct_use, name='contact'),
    path('supermarket/', views.supermarket, name='supermarket'),
    path('login/', views.login, name='login'),
    path('profile/', views.profile, name='profile'),
    path('orders/', views.orders, name='orders'),
    path('comments/', views.comments, name='comments'),
    path('favorites/', views.favorites, name='favorites'),
    path('ticketing_modal/', views.ticketing_modal, name='ticketing-modal'),
    path('checkout/', views.checkout, name='checkout'),
    path('categories/', views.categories, name='categories'),
    path('digital/', views.digital, name='digital'),
    path('art_culture/', views.art_culture, name='art-culture'),
    path('fashion/', views.fashion, name='fashion'),
    path('addresses/', views.addresses, name='addresses'),
    path('user/', views.user, name='user'),
    path('rules_and_conditions/', views.rules_and_conditions, name='rules-and-conditions'),
    path('logout/', views.logout, name='logout'),
    path('<slug:category>/<slug:subcategory>/', views.category_detail, name='category-detail'),
    path('<slug:category>/', views.category_detail, name='category-detail-root'),
]
