from rest_framework.serializers import ModelSerializer
from .models import Notebook


class NotebookSeralizer(ModelSerializer):

    class Meta:
        model = Notebook
        fields = "__all__"
