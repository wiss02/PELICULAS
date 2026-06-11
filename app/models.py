from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Pelicula(db.Model):
    __tablename__ = 'peliculas'
    
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(150), nullable=False)
    genero = db.Column(db.String(100), nullable=False)
    calificacion = db.Column(db.Float, nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'titulo': self.titulo,
            'genero': self.genero,
            'calificacion': self.calificacion
        }
    
    def __repr__(self):
        return f'<Pelicula {self.titulo}>'
