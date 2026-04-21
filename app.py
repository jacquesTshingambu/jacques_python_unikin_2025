from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuration SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///countries.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modèle Country
class Country(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(3), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "code": self.code,
            "name": self.name
        }

# Initialisation de la base
with app.app_context():
    db.create_all()

# 🔹 Ajouter un pays
@app.route('/countries', methods=['POST'])
def add_country():
    data = request.get_json()

    if not data or 'name' not in data or 'code' not in data:
        return jsonify({"error": "Nom et code du pays requis"}), 400

    # Vérifier si le code existe déjà
    existing = Country.query.filter_by(code=data['code']).first()
    if existing:
        return jsonify({"error": "Ce code de pays existe déjà"}), 400

    country = Country(code=data['code'], name=data['name'])
    db.session.add(country)
    db.session.commit()

    return jsonify(country.to_dict()), 201

# 🔹 Lister tous les pays
@app.route('/countries', methods=['GET'])
def get_countries():
    countries = Country.query.all()
    return jsonify([c.to_dict() for c in countries])

# 🔹 Supprimer un pays
@app.route('/countries/<int:id>', methods=['DELETE'])
def delete_country(id):
    country = Country.query.get(id)

    if not country:
        return jsonify({"error": "Pays non trouvé"}), 404

    db.session.delete(country)
    db.session.commit()

    return jsonify({"message": "Pays supprimé avec succès"})

# Lancer le serveur
if __name__ == '__main__':
    app.run(debug=True, port=5000)