from django.urls import path
from .views import NoteListCreateView,NoteDetailView
from django.http import HttpResponse

urlpatterns = [
    path('', lambda request: HttpResponse("API is working. Go to /api/notes/")),
    path('notes/',NoteListCreateView.as_view(),name='note-list-create'),
    path('notes/<int:pk>/',NoteDetailView.as_view(),name='note-detail'),

]
