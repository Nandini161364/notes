from notes.serializers import CreateNoteSerializer
from oauth2_provider.contrib.rest_framework import OAuth2Authentication
from oauth2_provider.decorators import protected_resource
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status


from notes.exceptions import NoFavoriteNotesException, invalidNoteException, NoteNotFoundException, UserNotFoundException


from notes.models import Notes, User, Comment, Collection

from .interactors.dtos import NoteDTO, UpdateNoteDTO
from .interactors.create_notes_interactor import CreateNotesInteractor
from .interactors.update_notes_interactor import UpdateNotesInteractor
from .interactors.get_notes_details_interactor import GetNotesDetailsInteractor
from .interactors.get_user_favorite_notes import GetFavoriteNotesOfUserInteractor
from .interactors.delete_notes_interactor import DeleteNotesInteractor

from .storages.notes_storage import NotesStorage
from .presenters.notes_presenter import NotesPresenter


# Create your views here.
@api_view(['POST'])
@authentication_classes([OAuth2Authentication])
@protected_resource(['write', 'admin'])

def create_notes(request):
    try:
        if not request.user or request.user.is_anonymous:
            return Response({'error': 'Authentication required.'}, status=401)

        title = request.data.get('title')
        content = request.data.get('content')
        notes_type = request.data.get('notes_type')

        create_notes_dto = NoteDTO(
            title=title,
            content=content,
            notes_type=notes_type,
            created_by=request.user.id,
        )
        
        interactor = CreateNotesInteractor(storage=NotesStorage(), presenter=NotesPresenter())

        response = interactor.create_note(create_notes_dto)

        return Response(response, status=201)
    
    except invalidNoteException as e:
        return Response(NotesPresenter().invalid_note_exception(e), status=400)
    
    except UserNotFoundException as e:
        return Response({'error': 'User not found'}, status=400)

# def create_notes(request):
#     serializer = CreateNoteSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
@authentication_classes([OAuth2Authentication])
@protected_resource(['write'])
def update_notes(request, note_id):
    try:
        user = request.data.get('created_by')
        title = request.data.get('title')
        content = request.data.get('content')
        notes_type = request.data.get('notes_type')

        update_notes_dto = UpdateNoteDTO(title=title, content=content, notes_type=notes_type)
        interactor = UpdateNotesInteractor(storage=NotesStorage(), presenter=NotesPresenter())
        response = interactor.update_note(note_id, update_notes_dto, user)
        return Response(response, status=200)
    except NoteNotFoundException as e:
        return Response(NotesPresenter().note_not_found_exception(e), status=400)
    


@api_view(['GET'])
@authentication_classes([OAuth2Authentication])
@protected_resource(['admin'])
def get_notes_details(request, note_id):
    try:
        interactor = GetNotesDetailsInteractor(storage=NotesStorage(), presenter=NotesPresenter())
        response = interactor.get_note_details(note_id)
        return Response(response, status=200)
    except NoteNotFoundException as e:
        return Response(NotesPresenter().note_not_found_exception(e), status=404)
    


@api_view(['GET'])
@authentication_classes([OAuth2Authentication])
@protected_resource(['admin'])
def user_favorite_notes(request, user_id):
    try:
        interactor = GetFavoriteNotesOfUserInteractor(storage=NotesStorage(), presenter=NotesPresenter())
        response = interactor.get_favorite_notes_of_user(user_id)
        return Response(response, status=200)
    except UserNotFoundException as e:
        return Response(NotesPresenter().user_not_found_exception(e), status=404)
    except NoFavoriteNotesException as e:
        return Response(NotesPresenter().no_favorite_notes_found_exception(e), status=404)


@api_view(['DELETE'])
@authentication_classes([OAuth2Authentication])
@protected_resource(['admin'])
def delete_note(request, note_id):
    try:
        interactor = DeleteNotesInteractor(storage=NotesStorage(), presenter=NotesPresenter())
        response = interactor.delete_note(note_id)
        return Response(response, status=200)
    except NoteNotFoundException as e:
        return Response(NotesPresenter().note_not_found_exception(e), status=404)