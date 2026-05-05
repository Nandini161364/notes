from django.contrib import admin
from .models import User, Notes, Comment, Collection, VersionHistory, Tag, FavoriteNotes, NoteShare

class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'email')
    search_fields = ('username', 'email')

class NoteAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_by', 'created_at', 'shared_with_count')
    search_fields = ('title', 'content')
    list_filter = ('created_at', 'created_by')
    readonly_fields = ('created_at',)
    raw_id_fields = ('created_by',)

    fieldsets = (
        ('Basic Info', {
            'fields': ('title', 'content', 'created_by')
        }),
        ('Metadata', {
            'fields': ('created_at',)
        }),
    )

    def shared_with_count(self, obj):
        return obj.shared_notes.count()
    shared_with_count.short_description = 'Shared With Count'
    shared_with_count.empty_value_display = '0'


class SharedNoteAdmin(admin.ModelAdmin):
    list_display = ('id', 'note', 'shared_with', 'note__title', 'note__created_by')
    search_fields = ('note__title', 'shared_with__username')
    list_filter = ('shared_at',)

    date_hierarchy = 'note__created_at'

    list_select_related = ('note', 'shared_with')


admin.site.register(User, UserAdmin)
admin.site.register(Notes, NoteAdmin)
admin.site.register(Comment)
admin.site.register(Collection)
admin.site.register(VersionHistory)
admin.site.register(Tag)
admin.site.register(FavoriteNotes)
admin.site.register(NoteShare)