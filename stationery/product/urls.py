from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('items/', views.item_list, name='item_list'),
    path('items/add/', views.item_add, name='item_add'),
    path('items/<str:pk>/edit/', views.item_edit, name='item_edit'),
    path('items/<str:pk>/delete/', views.item_delete, name='item_delete'),

    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.category_add, name='category_add'),
   path('categories/<str:pk>/edit/', views.category_edit, name='category_edit'),
path('categories/<str:pk>/delete/', views.category_delete, name='category_delete'),
    path('reports/', views.reports, name='reports'),
    path('settings/', views.settings_view, name='settings_view'),
]