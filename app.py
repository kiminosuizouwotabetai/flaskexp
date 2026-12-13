import os

from flask import Flask, abort, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-change-me")

FILMS = [
    {
        "id": 1,
        "title": "Побег из Шоушенка",
        "director": "Фрэнк Дарабонт",
        "year": 1994,
        "genre": "драма",
        "rating": 9.3,
        "description": "Банкир Энди Дюфрейн попадает в тюрьму за преступление, которого не совершал, и находит способ сохранить надежду.",
    },
    {
        "id": 2,
        "title": "Интерстеллар",
        "director": "Кристофер Нолан",
        "year": 2014,
        "genre": "фантастика",
        "rating": 8.7,
        "description": "Команда исследователей отправляется через червоточину, чтобы найти новый дом для человечества.",
    },
    {
        "id": 3,
        "title": "Отель Гранд Будапешт",
        "director": "Уэс Андерсон",
        "year": 2014,
        "genre": "комедия",
        "rating": 8.1,
        "description": "Консьерж и его верный помощник оказываются в центре истории о краже картины и семейном наследстве.",
    },
]


def find_film(film_id):
    return next((film for film in FILMS if film["id"] == film_id), None)


def get_film_or_404(film_id):
    film = find_film(film_id)
    if film is None:
        abort(404)
    return film


def next_id():
    return max((film["id"] for film in FILMS), default=0) + 1


def parse_form(form):
    errors = []
    title = form.get("title", "").strip()
    director = form.get("director", "").strip()
    genre = form.get("genre", "").strip()
    description = form.get("description", "").strip()

    try:
        year = int(form.get("year", ""))
        if not 1888 <= year <= 2100:
            errors.append("Год должен быть в диапазоне от 1888 до 2100.")
    except (TypeError, ValueError):
        year = None
        errors.append("Укажите год выпуска числом.")

    try:
        rating = float(form.get("rating", ""))
        if not 0 <= rating <= 10:
            errors.append("Рейтинг должен быть от 0 до 10.")
    except (TypeError, ValueError):
        rating = None
        errors.append("Укажите рейтинг числом.")

    if not title:
        errors.append("Название фильма обязательно.")
    if not director:
        errors.append("Укажите режиссёра.")
    if not genre:
        errors.append("Укажите жанр.")

    return {
        "title": title,
        "director": director,
        "year": year,
        "genre": genre,
        "rating": rating,
        "description": description,
    }, errors


@app.get("/")
def index():
    query = request.args.get("q", "").strip()
    films = FILMS
    if query:
        normalized = query.casefold()
        films = [film for film in FILMS if normalized in film["title"].casefold()]
    return render_template("index.html", films=films, query=query)


@app.get("/films/<int:film_id>")
def film_detail(film_id):
    return render_template("detail.html", film=get_film_or_404(film_id))


@app.route("/films/add", methods=["GET", "POST"])
def add_film():
    if request.method == "POST":
        data, errors = parse_form(request.form)
        if errors:
            for error in errors:
                flash(error, "error")
            return render_template("add.html", form=request.form), 400

        film = {"id": next_id(), **data}
        FILMS.append(film)
        flash(f"Фильм «{film['title']}» добавлен в коллекцию.", "success")
        return redirect(url_for("film_detail", film_id=film["id"]))

    return render_template("add.html", form={})


@app.route("/films/<int:film_id>/edit", methods=["GET", "POST"])
def edit_film(film_id):
    film = get_film_or_404(film_id)
    if request.method == "POST":
        data, errors = parse_form(request.form)
        if errors:
            for error in errors:
                flash(error, "error")
            return render_template("edit.html", film=film, form=request.form), 400

        film.update(data)
        flash(f"Фильм «{film['title']}» обновлён.", "success")
        return redirect(url_for("film_detail", film_id=film["id"]))

    return render_template("edit.html", film=film, form=film)


@app.post("/films/<int:film_id>/delete")
def delete_film(film_id):
    film = get_film_or_404(film_id)
    FILMS.remove(film)
    flash(f"Фильм «{film['title']}» удалён.", "success")
    return redirect(url_for("index"))


@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
