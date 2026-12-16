import pytest
from uuid import uuid4

from app import app, db
from app.models.usuario import Usuario
from app.services.usuario_service import cadastrar_usuario


@pytest.fixture(scope="session", autouse=True)
def banco_teste():
    with app.app_context():
        db.create_all()

    yield

    with app.app_context():
        db.session.remove()


@pytest.fixture(scope="session")
def base_url():
    return "http://127.0.0.1:5000"


@pytest.fixture
def dados_usuario():
    email = f"teste_{uuid4().hex[:10]}@email.com"

    dados = {
        "nome": "Usuário de Teste",
        "email": email,
        "senha": "Teste123456"
    }

    yield dados

    with app.app_context():
        usuario = db.session.scalar(
            db.select(Usuario).filter_by(email=email)
        )

        if usuario:
            db.session.delete(usuario)
            db.session.commit()


@pytest.fixture
def usuario_teste(dados_usuario):
    with app.app_context():
        cadastrar_usuario(
            dados_usuario["nome"],
            dados_usuario["email"],
            dados_usuario["senha"]
        )

    return dados_usuario