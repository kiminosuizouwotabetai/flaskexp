import unittest

from app import FILMS, app

ORIGINAL = [dict(film) for film in FILMS]


class FilmLibraryTestCase(unittest.TestCase):
    def setUp(self):
        FILMS[:] = [dict(film) for film in ORIGINAL]
        app.config.update(TESTING=True)
        self.client = app.test_client()

    def test_index_and_search(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Фильмотека".encode(), response.data)

        response = self.client.get("/?q=интерстеллар")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Интерстеллар".encode(), response.data)
        self.assertNotIn("Побег из Шоушенка".encode(), response.data)

    def test_add_edit_delete(self):
        add_page = self.client.get("/films/add")
        self.assertEqual(add_page.status_code, 200)
        self.assertIn("Добавить фильм".encode(), add_page.data)

        created = self.client.post(
            "/films/add",
            data={
                "title": "Дюна",
                "director": "Дени Вильнёв",
                "year": "2021",
                "genre": "фантастика",
                "rating": "8.0",
                "description": "Путешествие на Арракис.",
            },
            follow_redirects=True,
        )
        self.assertEqual(created.status_code, 200)
        self.assertIn("Дюна".encode(), created.data)
        film = next(film for film in FILMS if film["title"] == "Дюна")
        self.assertEqual(film["director"], "Дени Вильнёв")

        detail = self.client.get(f"/films/{film['id']}")
        self.assertEqual(detail.status_code, 200)

        edited = self.client.post(
            f"/films/{film['id']}/edit",
            data={
                "title": "Дюна: Часть вторая",
                "director": "Дени Вильнёв",
                "year": "2024",
                "genre": "фантастика",
                "rating": "8.5",
                "description": "Продолжение истории.",
            },
            follow_redirects=True,
        )
        self.assertEqual(edited.status_code, 200)
        self.assertIn("Дюна: Часть вторая".encode(), edited.data)

        deleted = self.client.post(f"/films/{film['id']}/delete")
        self.assertEqual(deleted.status_code, 302)
        self.assertEqual(self.client.get(f"/films/{film['id']}").status_code, 404)
        self.assertEqual(len(FILMS), len(ORIGINAL))

    def test_invalid_form_and_404(self):
        invalid = self.client.post(
            "/films/add",
            data={
                "title": "",
                "director": "",
                "year": "not-a-year",
                "genre": "",
                "rating": "11",
                "description": "",
            },
        )
        self.assertEqual(invalid.status_code, 400)
        self.assertIn("Укажите год выпуска числом".encode(), invalid.data)
        self.assertEqual(self.client.get("/films/99999").status_code, 404)


if __name__ == "__main__":
    unittest.main(verbosity=2)
