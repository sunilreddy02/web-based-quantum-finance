from rest_framework import viewsets
from .models import Shor
from .serializers import ShorSerializer


class ShorView(viewsets.ModelViewSet):
    queryset = Shor.objects.all()
    serializer_class = ShorSerializer
