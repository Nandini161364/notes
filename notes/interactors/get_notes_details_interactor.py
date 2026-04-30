
from notes.interactors.presenter_interfaces.create_notes_presenter import NotePresenterInterface
from notes.interactors.storage_interfaces.create_notes_storage import NotesStorageInterface
from notes.exceptions import NoteNotFoundException

class GetNotesDetailsInteractor:
    def __init__(self, storage: NotesStorageInterface, presenter: NotePresenterInterface):
        self.storage = storage
        self.presenter = presenter

    def get_note_details(self, note_id: int):
        note_details = self.storage.get_note_details_by_id(note_id)
        if not note_details:
            raise NoteNotFoundException(f"Note with id {note_id} not found")
       
        return self.presenter.get_notes_success_response(note_details)
    
