from django.contrib import admin
from .models import KursAriza


@admin.register(KursAriza)
class KursArizaAdmin(admin.ModelAdmin):
    list_display = ["full_name", "direction", "age", "phone_no"]
