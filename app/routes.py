from flask import Blueprint, request, jsonify
from app.models import db, Pelicula

bp = Blueprint('api', __name__, url_prefix='/api')

# Obtener todas las películas
@bp.route('/peliculas', methods=['GET'])
def get_peliculas():
    peliculas = db.session.execute(db.select(Pelicula)).scalars().all()
    return jsonify([pelicula.to_dict() for pelicula in peliculas]), 200

# Obtener una película por ID
@bp.route('/peliculas/<int:id>', methods=['GET'])
def get_pelicula(id):
    pelicula = db.session.get(Pelicula, id) # type: ignore
    if pelicula is None:
        return jsonify({'error': 'Película no encontrada'}), 404
    return jsonify(pelicula.to_dict()), 200

# Crear una nueva película
@bp.route('/peliculas', methods=['POST'])
def create_pelicula():
    data = request.get_json()
    
    # Validar campos obligatorios
    if not data or not 'titulo' in data or not 'genero' in data or not 'calificacion' in data:
        return jsonify({'error': 'Faltan campos obligatorios (titulo, genero, calificacion)'}), 400
    
    try:
        nueva_pelicula = Pelicula(
            titulo=data['titulo'], # type: ignore
            genero=data['genero'], # type: ignore
            calificacion=float(data['calificacion']) # type: ignore
        )
        db.session.add(nueva_pelicula) # type: ignore
        db.session.commit() # type: ignore
        return jsonify(nueva_pelicula.to_dict()), 201
    except ValueError:
        return jsonify({'error': 'La calificación debe ser un número válido'}), 400

# Actualizar una película existente
@bp.route('/peliculas/<int:id>', methods=['PUT', 'PATCH'])
def update_pelicula(id):
    pelicula = db.session.get(Pelicula, id) # type: ignore
    if pelicula is None:
        return jsonify({'error': 'Película no encontrada'}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Se requieren datos para actualizar'}), 400
        
    if 'titulo' in data:
        pelicula.titulo = data['titulo']
    if 'genero' in data:
        pelicula.genero = data['genero']
    if 'calificacion' in data:
        try:
            pelicula.calificacion = float(data['calificacion'])
        except ValueError:
            return jsonify({'error': 'La calificación debe ser un número válido'}), 400
            
    db.session.commit()
    return jsonify(pelicula.to_dict()), 200

# Eliminar una película
@bp.route('/peliculas/<int:id>', methods=['DELETE'])
def delete_pelicula(id):
    pelicula = db.session.get(Pelicula, id) # type: ignore
    if pelicula is None:
        return jsonify({'error': 'Película no encontrada'}), 404
        
    db.session.delete(pelicula) # type: ignore
    db.session.commit() # type: ignore
    return jsonify({'mensaje': 'Película eliminada correctamente'}), 200
