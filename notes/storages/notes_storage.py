from notes.models import Notes, User, VersionHistory
from notes.interactors.dtos import NoteDetailsDTO, NoteIdDTO, SharedNoteDTO

class NotesStorage:
    def _get_note_details_dto(self, note):
        return NoteDetailsDTO(
            id=note.id,
            title=note.title,
            content=note.content,
            notes_type=note.notes_type,
            created_by=note.created_by_id,
            version=note.version_number,
            comments_count=note.comments.count(),
            created_at=note.created_at,
            shared_with=[
                SharedNoteDTO(
                    user_id=share.shared_with_id,
                    role=share.role
                ) for share in note.shared_notes.all()
            ],
            tags=[tag.name for tag in note.tags.all()],
            updated_by=note.created_by.username if note.created_by else None
        )
    
    def create_note(self, note):
        self.note = note
        newNote = Notes.objects.create(title=note.title, content=note.content, notes_type=note.notes_type, created_by_id=note.created_by)
        return NoteIdDTO(id=newNote.id)
    
    def get_user_by_id(self, user_id):
        try:
            return User.objects.get(id=user_id)
        except User.DoesNotExist:
            return None
    
    def get_all_notes(self):
        return Notes.objects.select_related('created_by').prefetch_related('comments', 'tags', 'collections')
    
    def get_note_by_id(self, note_id):
        try:
            return Notes.objects.select_related('created_by').get(id=note_id)
        except Notes.DoesNotExist:
            return None
    
    def _get_note_with_full_details(self, note_id):
        try:
            return Notes.objects.select_related(
                'created_by'  
            ).prefetch_related(
                'comments__created_by',  
                'tags',                  
                'collections',             
                'shared_notes__shared_with',  
                'favorites__user'        
            ).get(id=note_id)
        except Notes.DoesNotExist:
            return None

    def get_note_details_by_id(self, note_id):
        note = self._get_note_with_full_details(note_id)
        if note is None:
            return None
        return self._get_note_details_dto(note)
        
    def update_note(self, note_id, updated_note):
        try:
            note = Notes.objects.select_related('created_by').get(id=note_id)
            
            VersionHistory.objects.create(
                note=note,
                version_number=note.version_number,
                content=note.content,
                title=note.title,
                edited_by_id=updated_note.edited_by if hasattr(updated_note, 'edited_by') else note.created_by_id
            )
            
            note.title = updated_note.title
            note.content = updated_note.content
            note.notes_type = updated_note.notes_type
            note.version_number += 1 
            note.save()
            
            return NoteIdDTO(id=note.id)
        except Notes.DoesNotExist:
            return None
        
    def _get_favorite_notes_by_user_id(self, user_id):
        favourite_notes = Notes.objects.filter(favorites__user_id=user_id).select_related('created_by').prefetch_related('favorites', 'comments', 'tags', 'collections', 'shared_notes')
        return favourite_notes

    def get_favorite_note_details_by_user_id(self, user_id):
        favourite_notes = self._get_favorite_notes_by_user_id(user_id)
        return [
            self._get_note_details_dto(note)
            for note in favourite_notes
        ]
    def delete_note(self, note_id):
        try:
            note = Notes.objects.get(id=note_id)
            note.delete()
            return True
        except Notes.DoesNotExist:
            return False
