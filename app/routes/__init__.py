
def registrar_rotas(app):

    from app.routes.paginas import paginas_bp
    from app.routes.mitos import mitos_bp
    from app.routes.personagens import personagens_bp

    from app.routes.autenticacao import autenticacao_bp
    from app.routes.perfil import perfil_bp
    from app.routes.posts import posts_bp
    from app.routes.quiz import quiz_bp

    app.register_blueprint(paginas_bp)
    app.register_blueprint(mitos_bp)
    app.register_blueprint(personagens_bp)

    app.register_blueprint(autenticacao_bp)
    app.register_blueprint(perfil_bp)
    app.register_blueprint(posts_bp)
    app.register_blueprint(quiz_bp)
