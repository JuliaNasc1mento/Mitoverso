from flask import Blueprint, render_template, abort

from app import db
from app.models.personagem import Personagem

personagens_bp = Blueprint("personagens", __name__)


# Deuses
@personagens_bp.route("/deuses")
def deuses():
    from app.services.personagem_service import buscar_por_categoria

    personagens = buscar_por_categoria("Deuses")

    return render_template(
        "gameficacao/deusescards.html",
        personagens=personagens
    )


# Espíritos
@personagens_bp.route("/espiritos")
def espiritos():
    from app.services.personagem_service import buscar_por_categoria

    personagens = buscar_por_categoria("Espíritos")

    return render_template(
        "gameficacao/espiritoscards.html",
        personagens=personagens
    )


# Heróis
@personagens_bp.route("/herois")
def herois():
    from app.services.personagem_service import buscar_por_categoria

    personagens = buscar_por_categoria("Heróis")

    return render_template(
        "gameficacao/heroiscards.html",
        personagens=personagens
    )


# Monstros
@personagens_bp.route("/monstros")
def monstros():
    from app.services.personagem_service import buscar_por_categoria

    personagens = buscar_por_categoria("Monstros")

    return render_template(
        "gameficacao/monstroscards.html",
        personagens=personagens
    )


# Primordiais
@personagens_bp.route("/primordiais")
def primordiais():
    from app.services.personagem_service import buscar_por_categoria

    personagens = buscar_por_categoria("Primordiais")

    return render_template(
        "gameficacao/primordiaiscards.html",
        personagens=personagens
    )


# Titãs
@personagens_bp.route("/titas")
def titas():
    from app.services.personagem_service import buscar_por_categoria

    personagens = buscar_por_categoria("Titãs")

    return render_template(
        "gameficacao/titascards.html",
        personagens=personagens
    )


# Detalhes do personagem
@personagens_bp.route("/personagem/<int:personagem_id>")
def detalhes_personagem(personagem_id):

    personagem = db.session.get(Personagem, personagem_id)

    if personagem is None:
        abort(404)

    return render_template(
        "gameficacao/personagens.html",
        personagem=personagem
    )
