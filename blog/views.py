from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator # Paginator'ı çağırdık
from .models import Blog

# 1. LİSTELEME VE SAYFALANDIRMA (PAGINATION) BURADA OLUR
def post_list(request):
    # Tüm blog yazılarını çek
    all_posts = Blog.objects.all()

    # Paginator'ı kur: "all_posts" listesini al, her sayfada 3 TANE göster.
    # (Sen 25 yapmıştın ama test etmek için 3 yapalım, sonra artırırsın)
    paginator = Paginator(all_posts, 1) 

    # URL'den sayfa numarasını al (Örn: ?page=2)
    page_number = request.GET.get('page')
    
    # O sayfanın verilerini getir
    page_obj = paginator.get_page(page_number)

    # DİKKAT: Artık 'posts' değil 'page_obj' gönderiyoruz!
    return render(request, 'blog/post_list.html', {'page_obj': page_obj})

# 2. DETAY SAYFASI (BURADA PAGINATION OLMAZ)
def post_detail(request, slug):
    post = get_object_or_404(Blog, slug=slug)
    return render(request, 'blog/post_detail.html', {'post': post})