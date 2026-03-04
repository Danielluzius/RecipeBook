from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RecipeViewSet

router = DefaultRouter()
router.register(r'recipes-list', RecipeViewSet, basename='recipe')

urlpatterns = [
    path('', include(router.urls)),
    path('recipes-detail/<int:pk>/', RecipeViewSet.as_view({'get': 'retrieve'}), name='recipe-detail'),
]
