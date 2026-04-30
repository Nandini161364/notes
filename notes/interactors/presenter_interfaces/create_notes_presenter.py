from abc import ABC, abstractmethod
    

class NotePresenterInterface(ABC):
   @abstractmethod
   def create_success_response(self, note):
       pass
   @abstractmethod
   def invalid_note_exception(self, exception):
       pass
   @abstractmethod
   def note_not_found_exception(self, exception):
       pass
   @abstractmethod
   def update_success_response(self, note):
       pass
   @abstractmethod
   def get_notes_success_response(self, note):
       pass
   @abstractmethod
   def format_favorite_notes_response(self, notes):
       pass
   @abstractmethod
   def user_not_found_exception(self, exception):
       pass
   @abstractmethod
   def no_favorite_notes_found_exception(self, exception):
       pass
