// Filtro de busca dos cards (Acervo de Mitos e páginas do Panteão)
document.addEventListener('DOMContentLoaded', function () {
    const campo = document.getElementById('campo-busca');
    if (!campo) return;

    // Remove acentos e ignora maiúsculas/minúsculas
    const normalizar = (texto) =>
        texto.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();

    // Cada card fica dentro de uma coluna (.col-*) do catálogo
    const colunas = Array.from(document.querySelectorAll('.myth-card'))
        .map((card) => card.closest('[class*="col-"]'))
        .filter(Boolean);

    if (colunas.length === 0) return;

    // Mensagem exibida quando nada é encontrado
    const aviso = document.createElement('div');
    aviso.className = 'col-12 text-center py-5 d-none';
    aviso.innerHTML =
        '<h3 class="text-white">Nenhum resultado encontrado</h3>' +
        '<p class="text-muted-custom">Tente pesquisar por outro nome.</p>';
    colunas[0].parentElement.appendChild(aviso);

    campo.addEventListener('input', function () {
        const termo = normalizar(campo.value);
        let visiveis = 0;

        colunas.forEach((coluna) => {
            const titulo = coluna.querySelector('h3');
            const texto = normalizar(titulo ? titulo.textContent : coluna.textContent);
            const mostrar = texto.includes(termo);
            coluna.classList.toggle('d-none', !mostrar);
            if (mostrar) visiveis++;
        });

        aviso.classList.toggle('d-none', visiveis > 0);
    });
});
