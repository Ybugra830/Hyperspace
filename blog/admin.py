from django.contrib import admin
from .models import Blog

# Register your models here.
@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    # 1. Tabloda hangi sütunlar görünsün?
    list_display = ('title', 'slug', 'author')
    
    # 2. Arama çubuğu hangi alanlarda arama yapsın?
    # (Resimde 'description' yazıyor ama modelinde 'content' var, doğrusu content)
    search_fields = ('title', 'content') 
    
    # 3. Sağ tarafa filtreleme kutusu ekle
    list_filter = ('author',)
    
    # 4. Yazar seçerken binlerce kişi arasından scroll yapmak yerine büyüteçle arat
    # (Resimde 'row_id_fields' yazıyor, doğrusu 'raw_id_fields')
    raw_id_fields = ['author']