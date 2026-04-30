from django.urls import path
from .views import create_notes, delete_note, get_notes_details, update_notes, user_favorite_notes

urlpatterns = [
    path('create_note/', create_notes, name='create_note'),
    path('update_note/<int:note_id>/', update_notes, name='update_note'),
    path('get_note_details/<int:note_id>/', get_notes_details, name='get_note_details'),
    path('user_favorite_notes/<int:user_id>/', user_favorite_notes, name='user_favorite_notes'),
    path('delete_note/<int:note_id>/', delete_note, name='delete_note'),
]