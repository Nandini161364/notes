class NotesPresenter:
    def invalid_note_exception(self, exception):
        return {
            'error': 'Invalid/Empty note content'
        }

    def create_success_response(self, note):
        return {
            'id': note.id,
            'message': 'Note created successfully'
        }
    def note_not_found_exception(self, exception):
        return {
            'error': 'Note with the given ID does not exist'
        }
    def update_success_response(self, note):
        return {
            'id': note.id,
            'message': 'Note updated successfully'
        }
    def get_notes_success_response(self, note):
        return {
            'id': note.id,
            'title': note.title,
            'content': note.content,
            'notes_type': note.notes_type,
            'created_by': note.created_by,
            'version': note.version,
            'comments_count': note.comments_count,
            'created_at': note.created_at.isoformat(),
            'shared_with': [
                {
                    'user_id': share.user_id,
                    'role': share.role
                } for share in note.shared_with
            ],
            'tags': note.tags,
            'updated_by': note.updated_by
        }
    def format_favorite_notes_response(self, notes):
        return [
            {
                'id': note.id,
                'title': note.title,
                'content': note.content,
                'notes_type': note.notes_type,
                'created_by': note.created_by,
                'version': note.version,
                'comments_count': note.comments_count,
                'created_at': note.created_at.isoformat(),
                'shared_with': [
                    {
                        'user_id': share.user_id,
                        'role': share.role
                    } for share in note.shared_with
                ],
                'tags': note.tags,
                'updated_by': note.updated_by
            } for note in notes
        ]
    def user_not_found_exception(self, exception):
        return {
            'error': 'User with the given ID does not exist'
        }
    def no_favorite_notes_found_exception(self, exception):
        return {
            'message': 'No favorite notes found for the user'
        }
    def delete_note_success_response(self, note_id):
        return {
            'id': note_id,
            'message': 'Note deleted successfully'
        }