from django.contrib import admin
from .models import chaiVarity,Review,Store,ChaiCertificate

# Register your models here.

class ReviewInline(admin.TabularInline): #tabularinline or stackedinline used to show related model in the same page
    model=Review
    extra=1

class chaiVarityAdmin(admin.ModelAdmin):
    list_display=('name','type','date_added') #fields to be displayed in the admin panel its a tuple
    search_fields=('name','type')
    list_filter=('type','date_added')
    inlines=[ReviewInline] #inline to show related model in the same page

class StoreAdmin(admin.ModelAdmin):
    list_display=('name','location')
    search_fields=('name','location')
    list_filter=('location',)
    filter_horizontal=('chai_varieties',) #to show many to many field in horizontal filter
    
class ChaiCertificateAdmin(admin.ModelAdmin):
    list_display=('chai','issued_by','issue_date','certificate_number','valid_until')
  
admin.site.register(chaiVarity,chaiVarityAdmin)
admin.site.register(Store,StoreAdmin)
admin.site.register(ChaiCertificate,ChaiCertificateAdmin)

