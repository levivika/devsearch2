from django.contrib import admin
from .models import Profile, Skills, Message
from projects.models import Project

admin.site.register(Profile)
admin.site.register(Skills)
admin.site.register(Message)

