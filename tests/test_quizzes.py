import pytest

from app import app, db
from app.models.quiz import Pergunta, TentativaQuiz
from app.models.usuario import Usuario
from app.services.quiz_seed import cadastrar_perguntas_iniciais


@pytest.fixture
def perguntas_iniciais():
    with app.app_context():
        cadastrar_perguntas_iniciais()


def fazer_login(page, base_url, usuario):
    page.goto(f"{base_url}/login")

    page.locator("#email").fill(usuario["email"])
    page.locator("#senha").fill(usuario["senha"])
    page.locator("#entrar").click()


def responder_quiz_corretamente(page, base_url, usuario):
    fazer_login(page, base_url, usuario)

    page.goto(f"{base_url}/quiz/1")

    # Identifica as perguntas sorteadas para esta rodada
    nomes = page.locator(
        'input[type="radio"]'
    ).evaluate_all(
        "(elementos) => [...new Set(elementos.map(e => e.name))]"
    )

    assert len(nomes) == 5

    # Busca no banco a alternativa correta de cada pergunta
    with app.app_context():
        for nome in nomes:
            id_pergunta = int(nome.replace("pergunta_", ""))

            pergunta = db.session.get(Pergunta, id_pergunta)

            assert pergunta is not None

            correta = pergunta.correta

            page.locator(
                f'input[name="{nome}"][value="{correta}"]'
            ).check()

    page.get_by_role(
        "button",
        name="Enviar respostas"
    ).click()

    return len(nomes)


def test_enviar_respostas_quiz(page, base_url, usuario_teste, perguntas_iniciais):
    total = responder_quiz_corretamente(
        page,
        base_url,
        usuario_teste
    )

    assert page.get_by_text(f"{total} / {total}").is_visible()
    assert page.get_by_text("50 pontos").is_visible()
    assert page.get_by_text("Novo recorde neste nível!").is_visible()


def test_registrar_tentativa_quiz(page, base_url, usuario_teste, perguntas_iniciais):
    total = responder_quiz_corretamente(
        page,
        base_url,
        usuario_teste
    )

    with app.app_context():
        usuario = db.session.scalar(
            db.select(Usuario).filter_by(
                email=usuario_teste["email"]
            )
        )

        tentativa = db.session.scalar(
            db.select(TentativaQuiz)
            .where(TentativaQuiz.id_usuario == usuario.id)
            .where(TentativaQuiz.nivel == 1)
            .order_by(TentativaQuiz.id.desc())
        )

        assert tentativa is not None
        assert tentativa.id_usuario == usuario.id
        assert tentativa.nivel == 1
        assert tentativa.acertos == total
        assert tentativa.total == total
        assert tentativa.pontos == 50
