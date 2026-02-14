from django.contrib import admin
from .models import Service

# Modeli admin paneline kaydediyoruz ve özelleştiriyoruz
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    # Tabloda hangi sütunlar görünsün?
    list_display = ('title', 'is_featured', 'slug')
    
    # Arama çubuğu hangi alanlarda arama yapsın?
    search_fields = ('title', 'description')
    
    # Sağ tarafta filtreleme menüsü olsun mu?
    list_filter = ('is_featured',)