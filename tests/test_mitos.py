import pytest

from app import app, db
from app.models.mito import Mito


@pytest.fixture
def mito_teste():
    with app.app_context():
        mito = Mito(
            titulo="Mito de Teste",
            resumo="Resumo utilizado para testar o acervo.",
            conteudo="Conteúdo utilizado para testar os detalhes do mito.",
            acessos=0
        )

        db.session.add(mito)
        db.session.commit()

        mito_id = mito.id

    yield mito_id

    with app.app_context():
        mito = db.session.get(Mito, mito_id)

        if mito:
            db.session.delete(mito)
            db.session.commit()


def test_listar_mitos(page, base_url, mito_teste):
    page.goto(f"{base_url}/principal")

    assert page.get_by_text("Acervo de Mitos").is_visible()

    assert page.get_by_role(
        "heading", name="Mito de Teste"
    ).is_visible()

    assert page.get_by_role(
        "link", name="Explorar mais"
    ).is_visible()


def test_visualizar_mito(page, base_url, mito_teste):
    page.goto(f"{base_url}/mito/{mito_teste}")

    assert page.get_by_role(
        "heading", name="Mito de Teste"
    ).is_visible()

    assert page.get_by_text(
        "Resumo utilizado para testar o acervo."
    ).is_visible()

    assert page.get_by_text(
        "Conteúdo utilizado para testar os detalhes do mito."
    ).is_visible()

    with app.app_context():
        mito = db.session.get(Mito, mito_teste)

        assert mito.acessos == 1
