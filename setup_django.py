import os

files = {
    "requirements.txt": "Django==5.0.4\nPillow==10.3.0\n",
    "manage.py": """#!/usr/bin/env python
import os
import sys

def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'loco_project.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed?"
        ) from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
""",
    "loco_project/__init__.py": "",
    "loco_project/settings.py": """import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'django-insecure-loco-secret-key-for-dev'
DEBUG = True
ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'users',
    'core',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'loco_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'loco_project.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
AUTH_USER_MODEL = 'users.CustomUser'
""",
    "loco_project/urls.py": """from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('users/', include('users.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
""",
    "loco_project/wsgi.py": """import os
from django.core.wsgi import get_wsgi_application
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'loco_project.settings')
application = get_wsgi_application()
""",
    "users/__init__.py": "",
    "users/apps.py": """from django.apps import AppConfig
class UsersConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'users'
""",
    "users/models.py": """from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    bio = models.TextField(blank=True, null=True)
    locality = models.CharField(max_length=255, blank=True, null=True)
    city = models.CharField(max_length=255, blank=True, null=True)
    society_name = models.CharField(max_length=255, blank=True, null=True)
    interests = models.CharField(max_length=255, blank=True, null=True)
    occupation = models.CharField(max_length=255, blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)

    def __str__(self):
        return self.username
""",
    "users/admin.py": """from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Profile Info', {'fields': ('bio', 'locality', 'city', 'society_name', 'interests', 'occupation', 'is_verified', 'profile_picture')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)
""",
    "users/urls.py": """from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/<str:username>/', views.profile_view, name='profile'),
]
""",
    "users/views.py": """from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from .models import CustomUser

def login_view(request): return render(request, 'users/login.html')
def register_view(request): return render(request, 'users/register.html')
def logout_view(request): 
    logout(request)
    return redirect('home')
def profile_view(request, username): return render(request, 'users/profile.html')
""",
    "core/__init__.py": "",
    "core/apps.py": """from django.apps import AppConfig
class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'
""",
    "core/models.py": """from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class Society(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    location = models.CharField(max_length=255)
    admin = models.ForeignKey(User, on_delete=models.CASCADE, related_name='administered_societies')
    members = models.ManyToManyField(User, related_name='societies', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    image = models.ImageField(upload_to='posts/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(User, related_name='liked_posts', blank=True)
    
    def __str__(self):
        return f"Post by {self.author.username} at {self.created_at}"

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class Event(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    date_time = models.DateTimeField()
    location = models.CharField(max_length=255)
    organizer = models.ForeignKey(User, on_delete=models.CASCADE)
    participants = models.ManyToManyField(User, related_name='joined_events', blank=True)
    image = models.ImageField(upload_to='events/', blank=True, null=True)

class Business(models.Model):
    name = models.CharField(max_length=255)
    category = models.CharField(max_length=100)
    description = models.TextField()
    contact_info = models.CharField(max_length=255)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='businesses/', blank=True, null=True)

class Alert(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    location = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    is_urgent = models.BooleanField(default=False)

class VerifiedHelp(models.Model):
    category = models.CharField(max_length=100)
    name = models.CharField(max_length=255)
    contact_info = models.CharField(max_length=255)
    recommended_by = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField(default=5)

class NeedRequest(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    is_fulfilled = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

class ChatMessage(models.Model):
    sender = models.ForeignKey(User, related_name='sent_messages', on_delete=models.CASCADE)
    receiver = models.ForeignKey(User, related_name='received_messages', on_delete=models.CASCADE)
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
""",
    "core/admin.py": """from django.contrib import admin
from .models import Society, Post, Comment, Event, Business, Alert, VerifiedHelp, NeedRequest, ChatMessage

admin.site.register(Society)
admin.site.register(Post)
admin.site.register(Comment)
admin.site.register(Event)
admin.site.register(Business)
admin.site.register(Alert)
admin.site.register(VerifiedHelp)
admin.site.register(NeedRequest)
admin.site.register(ChatMessage)
""",
    "core/urls.py": """from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('societies/', views.societies_list, name='societies'),
    path('events/', views.events_list, name='events'),
    path('businesses/', views.businesses_list, name='businesses'),
    path('alerts/', views.alerts_list, name='alerts'),
    path('help/', views.help_list, name='help'),
    path('needs/', views.needs_list, name='needs'),
    path('chat/', views.chat_list, name='chat'),
]
""",
    "core/views.py": """from django.shortcuts import render
from .models import Post, Society, Event, Business, Alert, VerifiedHelp, NeedRequest

def home(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'core/home.html', {'posts': posts})

def societies_list(request):
    societies = Society.objects.all()
    return render(request, 'core/societies.html', {'societies': societies})

def events_list(request):
    events = Event.objects.all()
    return render(request, 'core/events.html', {'events': events})

def businesses_list(request):
    businesses = Business.objects.all()
    return render(request, 'core/businesses.html', {'businesses': businesses})

def alerts_list(request):
    alerts = Alert.objects.all().order_by('-created_at')
    return render(request, 'core/alerts.html', {'alerts': alerts})

def help_list(request):
    helps = VerifiedHelp.objects.all()
    return render(request, 'core/help.html', {'helps': helps})

def needs_list(request):
    needs = NeedRequest.objects.all().order_by('-created_at')
    return render(request, 'core/needs.html', {'needs': needs})

def chat_list(request):
    return render(request, 'core/chat.html')
"""
}

base_dir = r"d:\projects\loco"
os.makedirs(base_dir, exist_ok=True)
os.makedirs(os.path.join(base_dir, "static/images"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "media"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "templates/core"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "templates/users"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "templates/components"), exist_ok=True)

for path, content in files.items():
    full_path = os.path.join(base_dir, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

print("Django project structured successfully!")
