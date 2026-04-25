from rest_framework.viewsets import ModelViewSet
from .seralizers import CateogrySerializers, ProductSerializers, MashinaSerializers, PhoneSerializers, LcenterSerializers, MovieSerializers
from .models import Cateogry, Product, Mashina, Phone, Lcenter, Movie


# Create your views here.

class CateogryViewSet(ModelViewSet):
    queryset = Cateogry.objects.all()
    serializer_class = CateogrySerializers


class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializers



class MashinaViewSet(ModelViewSet):
    queryset = Mashina.objects.all()
    serializer_class = MashinaSerializers

class PhoneViewSet(ModelViewSet):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializers



class LcenterViewSet(ModelViewSet):
    queryset = Lcenter.objects.all()
    serializer_class = LcenterSerializers
    
class MovieViewset(ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializers