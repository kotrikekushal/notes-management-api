from rest_framework import generics
from .models import Note
from .serializer import NoteSerializer
from rest_framework import filters
from rest_framework.permissions import IsAuthenticated

class NoteListCreateView(generics.ListCreateAPIView):
    
    serializer_class = NoteSerializer
    permission_classes = [IsAuthenticated]

    filter_backends = [filters.SearchFilter,filters.OrderingFilter]
    search_fields = ['title','content']
    ordering_fields = ['title','created_at']
    ordering = ['-created_at']

    def get_queryset(self):
        user = self.request.user

        if user.is_staff:
            return Note.objects.all()

        return Note.objects.filter(user=user)
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        

class NoteDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = NoteSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        user = self.request.user

        if user.is_staff:
            return Note.objects.all()

        return Note.objects.filter(user=user)





