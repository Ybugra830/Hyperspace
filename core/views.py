from services.models import Service
from django.shortcuts import render, redirect
from blog.models import Blog
from django.core.mail import send_mail
from django.contrib import messages # Ekrana "Gönderildi" mesajı basmak için
from django.conf import settings

def index(request):
    # Öne çıkan servisleri çek
    featured_services = Service.objects.filter(is_featured=True)
    
    # Son eklenen 3 blog yazısını çek (Tarihe göre tersten sırala: -created_at)
    latest_posts = Blog.objects.all().order_by('-created_at')[:3] # <--- 2. Son 3 yazıyı al

    context = {
        "name": "Yaşar",
        "age": 23,
        "featured_services": featured_services,
        "latest_posts": latest_posts, # <--- 3. HTML'e gönder
    }

def index(request):
    # 1. POST İSTEĞİ Mİ? (Form doldurulup gönder tuşuna basıldı mı?)
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        try:
            # E-posta Konusu ve İçeriği Hazırla
            subject = f"Hyperspace İletişim Formu: {name}"
            email_message = f"Mesajı Gönderen: {name}\nE-posta: {email}\n\nMesaj İçeriği:\n{message}"
            
            # E-postayı Gönder (Kimden, Kime)
            send_mail(
                subject,
                email_message,
                settings.EMAIL_HOST_USER, # Gönderen (Senin Gmailin)
                [settings.EMAIL_HOST_USER], # Alıcı (Yine Senin Gmailin - kendine mail atıyorsun)
                fail_silently=False,
            )
            # Başarılı Mesajı Ekle
            messages.success(request, 'Mesajınız başarıyla gönderildi! En kısa sürede döneceğiz.')
        except Exception as e:
            # Hata Mesajı Ekle
            messages.error(request, f'Bir hata oluştu: {e}')
        
        # Sayfayı yenile (Formun tekrar gönderilmesini önler)
        return redirect('index')

    # 2. NORMAL SAYFA GÖSTERİMİ (GET İsteği)
    featured_services = Service.objects.filter(is_featured=True)
    latest_posts = Blog.objects.all().order_by('-created_at')[:3]

    context = {
        "featured_services": featured_services,
        "latest_posts": latest_posts,
    }


    return render(request, 'index.html', context)