var res = document.getElementById('Resultado')
function aviso() {
    res.textContent = "Teste"
}
var botao = document.getElementById('botao')
botao.addEventListener('click', aviso)