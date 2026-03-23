from flask import request
from flask_restx import Resource, fields
import controllers

def register_routes(api):
    ns = api.namespace('api/articles', description='Opérations sur les articles')

    # ─── Modèles Swagger ──────────────────────────────────────────────────────

    article_input = api.model('ArticleInput', {
        'titre'    : fields.String(required=True,  example='Introduction au Web'),
        'contenu'  : fields.String(required=True,  example='Le web est composé de...'),
        'auteur'   : fields.String(required=True,  example='NDZIE'),
        'date'     : fields.String(required=False, example='2026-03-22'),
        'categorie': fields.String(required=False, example='Technologie'),
        'tags'     : fields.List(fields.String,    example=['web', 'backend'])
    })

    article_output = api.model('ArticleOutput', {
        'id'       : fields.Integer,
        'titre'    : fields.String,
        'contenu'  : fields.String,
        'auteur'   : fields.String,
        'date'     : fields.String,
        'categorie': fields.String,
        'tags'     : fields.List(fields.String)
    })

    # ─── /api/articles/ ───────────────────────────────────────────────────────

    @ns.route('/')
    class ArticleList(Resource):

        @ns.doc('Lister les articles')
        @ns.param('categorie', 'Filtrer par catégorie')
        @ns.param('auteur',    'Filtrer par auteur')
        @ns.param('date',      'Filtrer par date (YYYY-MM-DD)')
        def get(self):
            """Récupérer tous les articles avec filtres optionnels"""
            articles = controllers.lister_articles(
                categorie   = request.args.get('categorie'),
                auteur      = request.args.get('auteur'),
                date_filtre = request.args.get('date')
            )
            return {'articles': articles}, 200

        @ns.doc('Créer un article')
        @ns.expect(article_input)
        def post(self):
            """Créer un nouvel article"""
            data = api.payload

            valide, erreur = controllers.valider_creation(data)
            if not valide:
                return {'erreur': erreur}, 400

            try:
                article = controllers.creer_article(data)
                return {'message': 'Article créé avec succès', 'id': article.id}, 201
            except Exception as e:
                return {'erreur': 'Erreur serveur', 'detail': str(e)}, 500

    # ─── /api/articles/search ─────────────────────────────────────────────────

    @ns.route('/search')
    class ArticleSearch(Resource):

        @ns.doc('Rechercher des articles')
        @ns.param('query', 'Texte à rechercher dans le titre ou le contenu')
        def get(self):
            """Rechercher des articles par mot-clé"""
            query_text = request.args.get('query', '').strip()
            if not query_text:
                return {'erreur': "Le paramètre 'query' est obligatoire."}, 400

            resultats = controllers.rechercher_articles(query_text)
            return {'articles': resultats, 'total': len(resultats)}, 200

    # ─── /api/articles/<id> ───────────────────────────────────────────────────

    @ns.route('/<int:id>')
    @ns.param('id', "L'identifiant de l'article")
    class ArticleItem(Resource):

        @ns.doc('Lire un article')
        def get(self, id):
            """Récupérer un article par son ID"""
            article = controllers.chercher_article_par_id(id)
            if not article:
                return {'erreur': f'Article {id} introuvable.'}, 404
            return article.to_dict(), 200

        @ns.doc('Modifier un article')
        @ns.expect(article_input)
        def put(self, id):
            """Modifier un article existant"""
            article = controllers.chercher_article_par_id(id)
            if not article:
                return {'erreur': f'Article {id} introuvable.'}, 404

            data = api.payload
            valide, erreur = controllers.valider_modification(data)
            if not valide:
                return {'erreur': erreur}, 400

            try:
                article = controllers.modifier_article(article, data)
                return {'message': 'Article mis à jour avec succès', 'article': article.to_dict()}, 200
            except Exception as e:
                return {'erreur': 'Erreur serveur', 'detail': str(e)}, 500

        @ns.doc('Supprimer un article')
        def delete(self, id):
            """Supprimer un article"""
            article = controllers.chercher_article_par_id(id)
            if not article:
                return {'erreur': f'Article {id} introuvable.'}, 404

            try:
                controllers.supprimer_article(article)
                return {'message': f'Article {id} supprimé avec succès.'}, 200
            except Exception as e:
                return {'erreur': 'Erreur serveur', 'detail': str(e)}, 500
