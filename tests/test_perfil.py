def fazer_login(page, base_url, usuario):
    page.goto(f"{base_url}/login")

    page.locator("#email").fill(usuario["email"])
    page.locator("#senha").fill(usuario["senha"])

    page.locator("#entrar").click()


def test_acessar_perfil(page, base_url, usuario_teste):
    fazer_login(page, base_url, usuario_teste)

    page.goto(f"{base_url}/perfil")

    assert page.get_by_role(
        "heading", name=usuario_teste["nome"]
    ).is_visible()


def test_editar_perfil(page, base_url, usuario_teste):
    fazer_login(page, base_url, usuario_teste)

    page.goto(f"{base_url}/perfil/editar")

    novo_nome = "Usuário Atualizado"
    nova_bio = "Esta é uma bio de teste."

    page.locator("#nome").fill(novo_nome)
    page.locator("#bio").fill(nova_bio)

    page.locator("#enviar").click()

    assert page.get_by_text("Perfil atualizado!").is_visible()
    assert page.get_by_role(
        "heading", name=novo_nome
    ).is_visible()
    assert page.get_by_text(nova_bio).is_visible()


def test_editar_perfil_sem_login(page, base_url):
    page.goto(f"{base_url}/perfil/editar")

    assert "/login" in page.url
