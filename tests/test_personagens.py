import pytest

from app import app, db
from app.models.personagem import Personagem


@pytest.fixture
def personagem_teste():
    with app.app_context():
        personagem = Personagem(
            nome="Deus de Teste",
            categoria="Deuses",
            descricao="Descrição utilizada para testar o catálogo.",
            imagem="img/personagens/sem-imagem.png"
        )

        db.session.add(personagem)
        db.session.commit()

        personagem_id = personagem.id

    yield personagem_id

    with app.app_context():
        personagem = db.session.get(Personagem, personagem_id)

        if personagem:
            db.session.delete(personagem)
            db.session.commit()


def test_listar_personagens(page, base_url, personagem_teste):
    page.goto(f"{base_url}/deuses")

    assert page.get_by_role(
        "heading",
        name="Deuses da Mitologia Grega"
    ).is_visible()

    assert page.get_by_role(
        "heading",
        name="Deus de Teste"
    ).is_visible()

    assert page.get_by_role(
        "link",
        name="Explorar mais"
    ).is_visible()


def test_visualizar_personagem(page, base_url, personagem_teste):
    page.goto(f"{base_url}/personagem/{personagem_teste}")

    assert page.get_by_text("Deus de Teste").is_visible()
    assert page.get_by_text(
        "Descrição utilizada para testar o catálogo."
    ).is_visible()


def test_personagem_inexistente(page, base_url):
    page.goto(f"{base_url}/personagem/999999")

    assert page.locator("body").is_visible()
    assert page.title() != ""
    assert page.url.endswith("/personagem/999999")
    assert page.locator("body").inner_text().strip() != ""
