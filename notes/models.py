from django.db import models

# Create your models here.

class User(models.Model):
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)

    def __str__(self):
        return self.username

class Notes(models.Model):
    choices = [
        ('private', 'Private'),
        ('public', 'Public'),
    ]

    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    notes_type = models.CharField(max_length=50, choices=choices, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    version_number = models.IntegerField(default=1)

    def __str__(self):
        return self.title


class VersionHistory(models.Model):
    note = models.ForeignKey(Notes, on_delete=models.CASCADE, related_name='version_history')
    version_number = models.IntegerField()
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    edited_by = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)

    class Meta:
        unique_together = ('note', 'version_number')

    def __str__(self):
        return f'{self.note.title} - Version {self.version_number}'

class Comment(models.Model):
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments') 
    notes = models.ForeignKey(Notes, on_delete=models.CASCADE, related_name='comments')

    parent_comment = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE, related_name='replies')

    def __str__(self):
        return f'Comment by {self.created_by} on {self.notes}'
    
class Collection(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='collections')
    notes = models.ManyToManyField(Notes, related_name='collections')

    class Meta:
        unique_together = ('name', 'created_by')

    def __str__(self):
        return self.name


class NoteShare(models.Model):
    role_choices = [
        ('owner', 'Owner'),
        ('viewer', 'Viewer'),
        ('editor', 'Editor'),
    ]

    note = models.ForeignKey(Notes, on_delete=models.CASCADE, related_name='shared_notes')
    shared_with = models.ForeignKey(User, on_delete=models.CASCADE, related_name='shared_with')
    role = models.CharField(max_length=50, choices=role_choices)

    class Meta:
        unique_together = ('note', 'shared_with')

    def __str__(self):
        return f'{self.note.title} shared with {self.shared_with.username} as {self.role}'
    
class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    notes = models.ManyToManyField(Notes, related_name='tags')

    def __str__(self):
        return self.name

class FavoriteNotes(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites_of_user')
    note = models.ForeignKey(Notes, on_delete=models.CASCADE, related_name='favorites')

    class Meta:
        unique_together = ('user', 'note')

    def __str__(self):
        return f'{self.user.username}\'s favorite {self.note.title}'