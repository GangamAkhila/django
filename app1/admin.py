from django.contrib import admin

# Register your models here.
from app1.models import school
class school_admin(admin.ModelAdmin):
    list_display=['scl_id','scl_name','scl_headmaster']
admin.site.register(school,school_admin)
