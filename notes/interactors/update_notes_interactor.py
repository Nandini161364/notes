
from notes.interactors.presenter_interfaces.create_notes_presenter import NotePresenterInterface


from notes.interactors.storage_interfaces.create_notes_storage import NotesStorageInterface
from notes.exceptions import NoteNotFoundException, invalidNoteException


class UpdateNotesInteractor:
    def __init__(self, storage: NotesStorageInterface, presenter: NotePresenterInterface):
        self.storage = storage
        self.presenter = presenter

    def update_note(self, note_id, new_note_dto, user_id):
        existing_note = self.storage.get_note_by_id(note_id)
        if not existing_note:
            raise NoteNotFoundException("Note with the given ID does not exist.")
        
        if not new_note_dto.title and not new_note_dto.content and not new_note_dto.notes_type:
            raise invalidNoteException("At least one field must be provided for update.")
        
        updated_note_data = type('NoteUpdateData', (), {
            'title': new_note_dto.title if new_note_dto.title is not None else existing_note.title,
            'content': new_note_dto.content if new_note_dto.content is not None else existing_note.content,
            'notes_type': new_note_dto.notes_type if new_note_dto.notes_type is not None else existing_note.notes_type,
            'edited_by': user_id
        })()
        
        updated_note = self.storage.update_note(note_id, updated_note_data)
        
        return self.presenter.update_success_response(updated_note)
    
