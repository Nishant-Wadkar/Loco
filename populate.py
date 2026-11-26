import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'loco_project.settings')
django.setup()

from users.models import CustomUser
from core.models import Post, Society, Alert, NeedRequest, VerifiedHelp, Business, Event

# Create Superuser
if not CustomUser.objects.filter(username='admin').exists():
    CustomUser.objects.create_superuser('admin', 'admin@example.com', 'admin123')

# Create some dummy users
users_data = [
    {'username': 'rahul', 'locality': 'Bandra West'},
    {'username': 'ayesha', 'locality': 'Andheri East'},
    {'username': 'rohan', 'locality': 'Green Valley'},
]

for ud in users_data:
    if not CustomUser.objects.filter(username=ud['username']).exists():
        u = CustomUser.objects.create_user(ud['username'], f"{ud['username']}@example.com", 'password123')
        u.locality = ud['locality']
        u.save()

rahul = CustomUser.objects.get(username='rahul')
ayesha = CustomUser.objects.get(username='ayesha')
rohan = CustomUser.objects.get(username='rohan')

# Create a Society
if not Society.objects.exists():
    s = Society.objects.create(name='Nirmal Nagar Residents', description='Official society group', location='Bandra West', admin=rahul)
    s.members.add(rahul, ayesha)

# Create some Alerts
if not Alert.objects.exists():
    Alert.objects.create(title='Traffic Jam', description='Avoid linking road right now.', location='Bandra West', author=rahul, is_urgent=True)
    Alert.objects.create(title='No Water', description='Water cut expected till 5 PM.', location='Andheri East', author=ayesha, is_urgent=False)

# Create some Need Requests
if not NeedRequest.objects.exists():
    NeedRequest.objects.create(title='Need a drill machine for 2 hours!', description='Putting up some shelves, just need a drill machine quickly. Can pick up and drop back!', author=rahul)

# Create Verified Help
if not VerifiedHelp.objects.exists():
    VerifiedHelp.objects.create(category='Plumber', name='Ramesh Kumar', contact_info='9876543210', recommended_by=ayesha, rating=5)

# Create Business
if not Business.objects.exists():
    Business.objects.create(name='Brew & Bites Cafe', category='Cafe & Bakery', description='Best coffee in the neighborhood.', contact_info='9876543211', owner=rahul)

# Create Posts
if not Post.objects.exists():
    p1 = Post.objects.create(author=ayesha, content='Does anyone know a good plumber nearby? My kitchen sink is leaking and I need someone urgently! 🚰')
    p1.likes.add(rahul, rohan)
    p2 = Post.objects.create(author=rohan, content='Just spotted this beautiful sunset from the terrace today. Have a great weekend everyone! 🌅')
    p2.likes.add(ayesha)

print("Data populated successfully!")
