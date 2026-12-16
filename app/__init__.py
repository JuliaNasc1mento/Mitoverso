from datetime import datetime, timezone

from flask import Flask, render_template, request, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_wtf.csrf import CSRFProtect
from flask_login import LoginManager

from config import Config

db = SQLAlchemy()
migrate = Migrate()
csrf = CSRFProtect()
login_manager = LoginManager()

# Aplicação
app = Flask(__name__)
app.config.from_object(Config)

# Inicialização das extensões
db.init_app(app)
migrate.init_app(app, db)
csrf.init_app(app)
login_manager.init_app(app)

login_manager.login_view = "autenticacao.login"

# Modelos
from app import models
from app.models.mito import Mito
from app.models.personagem import Personagem

# Registro das rotas
from app.routes import registrar_rotas

registrar_rotas(app)

# Filtro para mostrar há quanto tempo um post foi publicado
@app.template_filter("tempo_atras")
def tempo_atras(data):

    if not data:
        return ""

    if data.tzinfo is None:
        data = data.replace(tzinfo=timezone.utc)

    segundos = int(
        (datetime.now(timezone.utc) - data).total_seconds()
    )

    if segundos < 60:
        return "agora"

    if segundos < 3600:
        return f"{segundos // 60} min"

    if segundos < 86400:
        return f"{segundos // 3600} h"

    if segundos < 604800:
        return f"{segundos // 86400} d"

    return data.strftime("%d/%m/%Y")

# Gera links de paginação mantendo os parâmetros atuais
@app.template_global()
def url_pagina(numero):

    argumentos = {
        **(request.view_args or {}),
        **request.args.to_dict(),
        "pagina": numero
    }

    return url_for(request.endpoint, **argumentos)