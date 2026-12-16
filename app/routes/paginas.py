from flask import Blueprint, render_template
from app.models.mito import Mito

paginas_bp = Blueprint("paginas", __name__)


# Página inicial
@paginas_bp.route("/")
def index():
    mitos_mais_acessados = (
        Mito.query
        .order_by(Mito.acessos.desc(), Mito.id.asc())
        .limit(4)
        .all()
    )

    return render_template(
        "index.html",
        mitos_mais_acessados=mitos_mais_acessados
    )


# Página principal
@paginas_bp.route("/principal")
def principal():
    mitos = Mito.query.order_by(Mito.id.asc()).all()

    return render_template(
        "principal.html",
        mitos=mitos
    )


# Cards
@paginas_bp.route("/cards")
def cards():
    return render_template("gameficacao/cards.html")


# Página do projeto
@paginas_bp.route("/projeto")
def projeto():
    return render_template("projeto.html")