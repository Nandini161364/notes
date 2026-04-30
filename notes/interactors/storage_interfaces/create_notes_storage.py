from ..dtos import NoteDetailsDTO, NoteDTO, NoteIdDTO, UpdateNoteDTO
from abc import ABC, abstractmethod

class NotesStorageInterface(ABC):
    @abstractmethod
    def create_note(self, note: NoteDTO) -> NoteIdDTO:
        pass

    @abstractmethod
    def get_note_by_id(self, note_id: int) -> NoteDTO:
        pass

    @abstractmethod
    def update_note(self, note_id: int, note_dto: UpdateNoteDTO) -> NoteIdDTO:
        pass

    @abstractmethod
    def get_favorite_note_details_by_user_id(self, user_id: int) -> list[NoteDetailsDTO]:
        pass

    @abstractmethod
    def get_note_details_by_id(self, note_id: int) -> NoteDetailsDTO:
        pass

    @abstractmethod
    def get_user_by_id(self, user_id: int):
        pass
