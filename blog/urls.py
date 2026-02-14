from django.urls import path
from . import views

urlpatterns = [
    # Blog ana sayfası (Tüm yazıların listelendiği yer)
    path('', views.post_list, name='post_list'),
    
    # Tekil blog yazısı sayfası (Detay sayfası)
    path('<slug:slug>/', views.post_detail, name='post_detail'),
]