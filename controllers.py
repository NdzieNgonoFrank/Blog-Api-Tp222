from models import db, Article
from datetime import date
import json

# ─── Validation ───────────────────────────────────────────────────────────────

def valider_creation(data):
    """Valide les données pour la création d'un article."""
    if not data.get('titre') or data['titre'].strip() == '':
        return False, "Le champ 'titre' est obligatoire et ne peut pas être vide."
    if not data.get('auteur') or data['auteur'].strip() == '':
        return False, "Le champ 'auteur' est obligatoire."
    if not data.get('contenu') or data['contenu'].strip() == '':
        return False, "Le champ 'contenu' est obligatoire."
    return True, None

def valider_modification(data):
    """Valide les données pour la modification d'un article."""
    if 'titre' in data and data['titre'].strip() == '':
        return False, "Le champ 'titre' ne peut pas être vide."
    if 'auteur' in data and data['auteur'].strip() == '':
        return False, "Le champ 'auteur' ne peut pas être vide."
    return True, None

# ─── Contrôleurs ──────────────────────────────────────────────────────────────

def creer_article(data):
    article = Article(
        titre     = data['titre'].strip(),
        contenu   = data['contenu'].strip(),
        auteur    = data['auteur'].strip(),
        date      = data.get('date', str(date.today())),
        categorie = data.get('categorie', '').strip(),
        tags      = json.dumps(data.get('tags', []))
    )
    db.session.add(article)
    db.session.commit()
    return article

def lister_articles(categorie=None, auteur=None, date_filtre=None):
    query = Article.query
    if categorie:
        query = query.filter_by(categorie=categorie)
    if auteur:
        query = query.filter_by(auteur=auteur)
    if date_filtre:
        query = query.filter_by(date=date_filtre)
    return [a.to_dict() for a in query.all()]

def chercher_article_par_id(id):
    return Article.query.get(id)

def rechercher_articles(query_text):
    resultats = Article.query.filter(
        db.or_(
            Article.titre.ilike(f'%{query_text}%'),
            Article.contenu.ilike(f'%{query_text}%')
        )
    ).all()
    return [a.to_dict() for a in resultats]

def modifier_article(article, data):
    if 'titre'     in data: article.titre     = data['titre'].strip()
    if 'contenu'   in data: article.contenu   = data['contenu'].strip()
    if 'auteur'    in data: article.auteur    = data['auteur'].strip()
    if 'categorie' in data: article.categorie = data['categorie'].strip()
    if 'tags'      in data: article.tags      = json.dumps(data['tags'])
    db.session.commit()
    return article

def supprimer_article(article):
    db.session.delete(article)
    db.session.commit()
