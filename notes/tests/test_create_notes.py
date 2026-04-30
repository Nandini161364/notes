import pytest

from notes.tests.factories import UserFactory

from notes.exceptions import invalidNoteException, UserNotFoundException

from notes.interactors.create_notes_interactor import CreateNotesInteractor
from notes.interactors.dtos import NoteDTO
from notes.storages.notes_storage import NotesStorage
from notes.presenters.notes_presenter import NotesPresenter

@pytest.mark.django_db
class TestCreateNotesInteractor:
    def test_create_note_success(self):
        user = UserFactory()
        note_dto = NoteDTO(title="Test Note", content="This is a test note.", created_by=user.id, notes_type="personal")
        interactor = CreateNotesInteractor(storage=NotesStorage(), presenter=NotesPresenter())
        response = interactor.create_note(note_dto)
        assert response["message"] == "Note created successfully"
        assert "id" in response

    def test_create_note_invalid_note_exception(self):
        user = UserFactory()
        note_dto = NoteDTO(title="", content="", created_by=user.id, notes_type="personal")
        interactor = CreateNotesInteractor(storage=NotesStorage(), presenter=NotesPresenter())
        with pytest.raises(invalidNoteException):
            interactor.create_note(note_dto)

    def test_create_note_user_not_found_exception(self):
        note_dto = NoteDTO(title="Test Note", content="This is a test note.", created_by=9999, notes_type="personal")
        interactor = CreateNotesInteractor(storage=NotesStorage(), presenter=NotesPresenter())
        with pytest.raises(UserNotFoundException):
            interactor.create_note(note_dto)
