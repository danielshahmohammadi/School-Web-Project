from django.test import SimpleTestCase
from django.urls import resolve, reverse


class PageRoutesTests(SimpleTestCase):
    route_names = (
        'home', 'about', 'product-list', 'contact-use', 'supermarket',
        'login', 'profile', 'orders', 'comments', 'favorites',
        'ticketing-modal', 'checkout', 'categories', 'digital',
        'art-culture', 'fashion', 'addresses', 'user',
        'rules-and-conditions', 'logout',
    )

    def test_named_routes_resolve_and_return_success(self):
        for route_name in self.route_names:
            with self.subTest(route_name=route_name):
                response = self.client.get(reverse(route_name))
                self.assertEqual(response.status_code, 200)

    def test_category_subcategory_routes(self):
        for path in (
            '/digital/mobile/', '/fashion/men/', '/home/kitchen/',
            '/beauty/skincare/', '/art_culture/books/',
            '/sports/equipment/', '/toys/games/',
        ):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)

    def test_unknown_subcategory_returns_not_found(self):
        response = self.client.get('/digital/not-real/')
        self.assertEqual(response.status_code, 404)

    def test_unknown_category_returns_not_found(self):
        response = self.client.get('/unknown-category/')
        self.assertEqual(response.status_code, 404)

    def test_url_configuration_resolves_admin(self):
        match = resolve('/admin/')
        self.assertIsNotNone(match)
