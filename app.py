import os

from dotenv import load_dotenv
from flask import Flask, render_template
from models import Movie, db


def create_app():
    load_dotenv()

    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('SQLALCHEMY_DATABASE_URI')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    if not app.config['SQLALCHEMY_DATABASE_URI']:
        raise RuntimeError('SQLALCHEMY_DATABASE_URI is not set. Create a .env file from .env.example.')

    db.init_app(app)

    @app.route('/')
    def index():
        # Sample data; this can later be replaced with queries to MariaDB.
        inception = Movie(
            id=1,
            title='Something',
            synopsis="Un voleur qui s'approprie les secrets de l'inconscient pour le compte de grandes entreprises...",
            poster='images/inception.jpg',
        )
        inception.showtimes = ['14h00', '18h00', '21h00']

        interstellar = Movie(
            id=2,
            title='Interstellar',
            synopsis="Un groupe d'explorateurs utilise une faille récemment découverte dans l'espace-temps...",
            poster='images/interstellar.jpg',
        )
        interstellar.showtimes = ['15h30', '20h00']

        return render_template('index.html', movies=[inception, interstellar])

    @app.route('/login')
    def login():
        return render_template('login.html')

    @app.route('/movie/1')
    def movie_details():
        return render_template('movie.html')

    @app.route('/admin/movie/add')
    def add_movie():
        return render_template('add_movie.html')

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
