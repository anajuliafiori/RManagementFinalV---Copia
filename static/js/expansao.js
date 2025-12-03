// static/js/expansao_pecas.js

document.addEventListener('DOMContentLoaded', function () {
    const toggleButtons = document.querySelectorAll('.toggle-pecas-btn');

    toggleButtons.forEach(button => {
        button.addEventListener('click', function () {
            const targetId = this.getAttribute('data-target');
            const container = document.getElementById(targetId);
            const isVisible = container.style.display === 'block';

            // Alterna visibilidade das peças
            container.style.display = isVisible ? 'none' : 'block';

            // Alterna o ícone do botão
            this.innerText = isVisible ? '▼ Peças Cadastradas' : '▲ Ocultar Peças';
        });
    });
});