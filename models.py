from flask_sqlalchemy import SQLAlchemy
from datetime import date
import json

db = SQLAlchemy()

class Article(db.Model):
    __tablename__ = 'articles'

    id        = db.Column(db.Integer, primary_key=True)
    titre     = db.Column(db.String(200), nullable=False)
    contenu   = db.Column(db.Text, nullable=False)
    auteur    = db.Column(db.String(100), nullable=False)
    date      = db.Column(db.String(20), default=str(date.today()))
    categorie = db.Column(db.String(100), default='')
    tags      = db.Column(db.Text, default='[]')

    def to_dict(self):
        return {
            'id'       : self.id,
            'titre'    : self.titre,
            'contenu'  : self.contenu,
            'auteur'   : self.auteur,
            'date'     : self.date,
            'categorie': self.categorie,
            'tags'     : json.loads(self.tags) if self.tags else []
        }
