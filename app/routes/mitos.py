from flask import Blueprint, render_template
from app import db
from app.models.mito import Mito

mitos_bp = Blueprint("mitos", __name__)


# Detalhes do mito
@mitos_bp.route("/mito/<int:mito_id>")
def detalhes_mito(mito_id):

    mito = Mito.query.get_or_404(mito_id)

    mito.acessos += 1
    db.session.commit()

    return render_template(
        "mito.html",
        mito=mito
    )