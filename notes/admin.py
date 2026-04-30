from django.contrib import admin
from .models import User, Notes, Comment, Collection, VersionHistory, Tag, FavoriteNotes, NoteShare

admin.site.register(User)
admin.site.register(Notes)
admin.site.register(Comment)
admin.site.register(Collection)
admin.site.register(VersionHistory)
admin.site.register(Tag)
admin.site.register(FavoriteNotes)
admin.site.register(NoteShare)