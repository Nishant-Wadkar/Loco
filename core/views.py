from django.shortcuts import render
from .models import Post, Society, Event, Business, Alert, VerifiedHelp, NeedRequest

def home(request):
    if request.user.is_authenticated and request.user.locality:
        # Filter feed to only show posts from the user's locality
        posts = Post.objects.filter(author__locality=request.user.locality).order_by('-created_at')
    else:
        # Show all posts if not logged in or no locality set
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
