#[ProjectName]/backend/myapp/admins.py

from django.contrib import admin
from .xml_models import Noun



@admin.register(Noun)
class NounAdmin(admin.ModelAdmin):
    list_display = ("mother_language", "no_sg_indef", "en_sg_indef", "category")
    search_fields = ("mother_language", "no_sg_indef", "en_sg_indef")
    list_filter = ("no_gender", "en_cont", "category")



