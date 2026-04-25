from rest_framework.routers import DefaultRouter
from .views import CateogryViewSet, ProductViewSet, MashinaViewSet, PhoneViewSet, LcenterViewSet, MovieViewset
from django.urls import path, include

r = DefaultRouter()
r.register("category", CateogryViewSet)
r.register("product", ProductViewSet)
r.register("mashina", MashinaViewSet)
r.register("phone", PhoneViewSet)
r.register("lcenter", LcenterViewSet)
r.register("movie", MovieViewset)


urlpatterns = [
    path("", include(r.urls)),
]

