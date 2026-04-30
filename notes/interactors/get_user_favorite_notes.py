
from notes.exceptions import NoFavoriteNotesException, UserNotFoundException
from notes.interactors.presenter_interfaces.create_notes_presenter import NotePresenterInterface
from notes.interactors.storage_interfaces.create_notes_storage import NotesStorageInterface

class GetFavoriteNotesOfUserInteractor:
    def __init__(self, storage: NotesStorageInterface, presenter: NotePresenterInterface):
        self.storage = storage
        self.presenter = presenter

    def get_favorite_notes_of_user(self, user_id):
        if not self.storage.get_user_by_id(user_id):
            raise UserNotFoundException(f"User with id {user_id} not found")
        
        favorite_notes = self.storage.get_favorite_note_details_by_user_id(user_id)
        if not favorite_notes:
            raise NoFavoriteNotesException(f"No favorite notes found for user with id {user_id}")
        
        return self.presenter.format_favorite_notes_response(favorite_notes)
