from notes.exceptions import invalidNoteException, UserNotFoundException
from notes.interactors.presenter_interfaces.create_notes_presenter import NotePresenterInterface
from notes.interactors.storage_interfaces.create_notes_storage import NotesStorageInterface

class CreateNotesInteractor:
    def __init__(self, storage: NotesStorageInterface, presenter: NotePresenterInterface):
        self.storage = storage
        self.presenter = presenter

    def create_note(self, note_dto):
        if not note_dto.title or not note_dto.content:
            raise invalidNoteException("Title and content cannot be empty.")
        
        user = self.storage.get_user_by_id(note_dto.created_by)
        if not user:
            raise UserNotFoundException("User not found.")
        
        note = self.storage.create_note(note_dto)
        
        return self.presenter.create_success_response(note)


