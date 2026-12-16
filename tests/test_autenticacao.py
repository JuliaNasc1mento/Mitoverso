def test_cadastro_usuario(page, base_url, dados_usuario):
    page.goto(f"{base_url}/cadastro")

    page.locator("#nome").fill(dados_usuario["nome"])
    page.locator("#email").fill(dados_usuario["email"])
    page.locator("#senha").fill(dados_usuario["senha"])
    page.locator("#confirmar_senha").fill(dados_usuario["senha"])

    page.locator("#enviar").click()

    assert page.url.endswith("/login")
    assert page.get_by_text(
        "Cadastro realizado com sucesso!"
    ).is_visible()


def test_cadastro_email_existente(
    page, base_url, usuario_teste
):
    page.goto(f"{base_url}/cadastro")

    page.locator("#nome").fill(usuario_teste["nome"])
    page.locator("#email").fill(usuario_teste["email"])
    page.locator("#senha").fill(usuario_teste["senha"])
    page.locator("#confirmar_senha").fill(usuario_teste["senha"])

    page.locator("#enviar").click()

    assert page.get_by_text(
        "E-mail já cadastrado."
    ).is_visible()


def test_login_sucesso(page, base_url, usuario_teste):
    page.goto(f"{base_url}/login")

    page.locator("#email").fill(usuario_teste["email"])
    page.locator("#senha").fill(usuario_teste["senha"])

    page.locator("#entrar").click()

    assert "/login" not in page.url


def test_login_senha_incorreta(
    page, base_url, usuario_teste
):
    page.goto(f"{base_url}/login")

    page.locator("#email").fill(usuario_teste["email"])
    page.locator("#senha").fill("SenhaErrada123")

    page.locator("#entrar").click()

    assert page.get_by_text(
        "E-mail ou senha incorretos."
    ).is_visible()