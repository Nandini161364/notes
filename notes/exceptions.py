class invalidNoteException(Exception):
    """Exception raised for invalid note operations."""
    pass

class NoteNotFoundException(Exception):
    """Exception raised when a note with the given ID does not exist."""
    pass

class UserNotFoundException(Exception):
    """Exception raised when a user with the given ID does not exist."""
    pass

class NoFavoriteNotesException(Exception):
    """Exception raised when a user has no favorite notes."""
    pass