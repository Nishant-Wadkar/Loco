import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'loco_project.settings')
django.setup()

from users.models import CustomUser

# Give all dummy users the locality 'Nigdi' so we can test the filtering
users_data = ['rahul', 'ayesha', 'rohan', 'admin']
for username in users_data:
    try:
        user = CustomUser.objects.get(username=username)
        user.locality = 'Nigdi'
        user.save()
    except CustomUser.DoesNotExist:
        pass

print("Updated dummy users to Nigdi.")
