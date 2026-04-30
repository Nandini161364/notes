from datetime import datetime
from typing import List, Optional

from attr import dataclass

@dataclass
class NoteDTO:
    title: str
    content: str
    created_by: int
    notes_type: str
    version_number: Optional[int] = None

@dataclass
class UpdateNoteDTO:
    title: Optional[str] = None
    content: Optional[str] = None
    notes_type: Optional[str] = None
    version_number: Optional[int] = None

@dataclass
class NoteIdDTO:
    id: int

@dataclass
class SharedNoteDTO:
    user_id: int
    role: str

@dataclass
class NoteDetailsDTO:
    id: int
    title: str
    content: str
    notes_type: str
    created_by: int
    version: int
    comments_count: int
    created_at: datetime
    shared_with: List[SharedNoteDTO]
    tags: List[str]
    updated_by: Optional[str] = None
