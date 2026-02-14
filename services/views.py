from django.shortcuts import render, get_object_or_404
from .models import Service

def service_list(request):
    services = Service.objects.all()
    return render(request, 'services/service_list.html', {'services': services})

# Yeni eklenen fonksiyon
def service_detail(request, slug):
    # Veritabanında bu slug'a sahip servisi bul, yoksa 404 hatası ver
    service = get_object_or_404(Service, slug=slug)
    
    return render(request, 'services/service_detail.html', {'service': service})