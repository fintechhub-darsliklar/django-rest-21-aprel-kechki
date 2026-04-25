from rest_framework.serializers import ModelSerializer
from .models import Cateogry, Product, Mashina, Phone, Lcenter, Movie


class CateogrySerializers(ModelSerializer):

    class Meta:

        model = Cateogry
        fields = "__all__"


class ProductSerializers(ModelSerializer):

    class Meta:

        model = Product
        fields = "__all__"


class MashinaSerializers(ModelSerializer):

    class Meta:
        model = Mashina
        fields = "__all__"

class PhoneSerializers(ModelSerializer):

    class Meta:
        model = Phone
        fields = "__all__"

class LcenterSerializers(ModelSerializer):

    class Meta:
        model = Lcenter
        fields = "__all__"


class MovieSerializers(ModelSerializer):

    class Meta:
        model = Movie
        fields = "__all__"



