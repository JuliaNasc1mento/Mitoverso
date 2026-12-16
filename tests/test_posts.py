import pytest

from app import app, db
from app.models.post import Post
from app.models.usuario import Usuario
from app.services.post_service import criar_post


def fazer_login(page, base_url, usuario):
    page.goto(f"{base_url}/login")
    page.locator("#email").fill(usuario["email"])
    page.locator("#senha").fill(usuario["senha"])
    page.locator("#entrar").click()


def test_criar_post(page, base_url, usuario_teste):
    fazer_login(page, base_url, usuario_teste)

    conteudo = "Esta é uma publicação de teste do Mitoverso."

    page.goto(f"{base_url}/posts")
    page.locator("#conteudo").fill(conteudo)
    page.locator("#enviar").click()

    assert page.get_by_text("Post publicado!").is_visible()

    with app.app_context():
        usuario = db.session.scalar(
            db.select(Usuario).filter_by(email=usuario_teste["email"])
        )

        post = db.session.scalar(
            db.select(Post)
            .where(Post.id_usuario == usuario.id)
            .where(Post.conteudo == conteudo)
        )

        assert post is not None
        assert post.id_usuario == usuario.id
        assert post.conteudo == conteudo


@pytest.fixture
def post_teste(usuario_teste):
    with app.app_context():
        usuario = db.session.scalar(
            db.select(Usuario).filter_by(email=usuario_teste["email"])
        )

        post = criar_post(
            usuario,
            "Publicação utilizada para testar o feed."
        )

        post_id = post.id

    yield post_id

    with app.app_context():
        post = db.session.get(Post, post_id)

        if post:
            db.session.delete(post)
            db.session.commit()


def test_listar_posts(page, base_url, post_teste):
    page.goto(f"{base_url}/posts")

    assert page.get_by_role("heading", name="Fórum").is_visible()
    assert page.get_by_text(
        "Publicação utilizada para testar o feed."
    ).is_visible()
