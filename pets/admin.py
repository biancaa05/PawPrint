from django.contrib import admin
from .models import Trait, UserProfile, Pet

admin.site.register(Trait)
admin.site.register(UserProfile)
admin.site.register(Pet)