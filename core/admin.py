from django.contrib import admin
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
