from rest_framework.viewsets import ModelViewSet
from .seralizers import NotebookSeralizer
from .models import Notebook


# Create your views here.

class NotebookViewSet(ModelViewSet):
    queryset = Notebook.objects.all()
    serializer_class = NotebookSeralizer

