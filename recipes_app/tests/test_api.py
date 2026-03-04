from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.authtoken.models import Token
from recipes_app.models import Recipe


class RecipeAPITestCaseHappy(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.token = Token.objects.create(user=self.user)
        self.auth_header = {'HTTP_AUTHORIZATION': f'Token {self.token.key}'}
        self.recipe = Recipe.objects.create(
            title='Tiramisu',
            description='Italienisches Dessert.',
            author=self.user,
        )

    def test_recipe_str(self):
        self.assertEqual(str(self.recipe), 'Tiramisu')

    def test_get_recipes_list_returns_200(self):
        response = self.client.get('/recipes-list/', **self.auth_header)
        self.assertEqual(response.status_code, 200)

    def test_post_with_auth_returns_201(self):
        data = {
            'title': 'Spaghetti Carbonara',
            'description': 'Klassisches italienisches Nudelgericht.',
            'author': self.user.id,
        }
        response = self.client.post(
            '/recipes-list/',
            data=data,
            content_type='application/json',
            **self.auth_header,
        )
        self.assertEqual(response.status_code, 201)

    def test_get_recipe_detail_returns_200(self):
        url = reverse('recipe-detail', kwargs={'pk': self.recipe.id})
        response = self.client.get(url, **self.auth_header)
        self.assertEqual(response.status_code, 200)


class RecipeAPITestCaseUnhappy(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.recipe = Recipe.objects.create(
            title='Tiramisu',
            description='Italienisches Dessert.',
            author=self.user,
        )

    def test_post_without_auth_returns_401(self):
        data = {
            'title': 'Spaghetti Carbonara',
            'description': 'Klassisches italienisches Nudelgericht.',
        }
        response = self.client.post('/recipes-list/', data=data, content_type='application/json')
        self.assertEqual(response.status_code, 401)

    def test_get_without_auth_returns_401(self):
        response = self.client.get('/recipes-list/')
        self.assertEqual(response.status_code, 401)

    def test_get_detail_without_auth_returns_401(self):
        url = reverse('recipe-detail', kwargs={'pk': self.recipe.id})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 401)

