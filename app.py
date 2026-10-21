from flask import Flask, render_template
from models import Movie, db

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cinema.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    db.init_app(app)
    
    @app.route('/')
    def index():
        # Simulating data that will later come from the database
        inception = Movie(
            id=1,
            title="Something",
            synopsis="Un voleur qui s'approprie les secrets de l'inconscient pour le compte de grandes entreprises...",
            poster="images/inception.jpg",
        )
        inception.showtimes = ["14h00", "18h00", "21h00"]

        interstellar = Movie(
            id=2,
            title="Interstellar",
            synopsis="Un groupe d'explorateurs utilise une faille récemment découverte dans l'espace-temps...",
            poster="images/interstellar.jpg",
        )
        interstellar.showtimes = ["15h30", "20h00"]

        movies_data = [inception, interstellar]
        # Passing the movies_data variable to the template as 'movies'
        return render_template('index.html', movies=movies_data)
    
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