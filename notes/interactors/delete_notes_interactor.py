
from notes.presenters.notes_presenter import NotesPresenter
from notes.storages.notes_storage import NotesStorage
from notes.exceptions import NoteNotFoundException



class DeleteNotesInteractor:
    def __init__(self, storage: NotesStorage, presenter: NotesPresenter):
        self.storage = storage
        self.presenter = presenter

    def delete_note(self, note_id):
        is_deleted = self.storage.delete_note(note_id)
        if not is_deleted:
            raise NoteNotFoundException(f"Note with id {note_id} not found")
        return self.presenter.delete_note_success_response(note_id)