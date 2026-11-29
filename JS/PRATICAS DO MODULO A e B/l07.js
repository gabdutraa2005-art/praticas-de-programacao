var dinheiro = Number (window.prompt('Quantos reais você tem?'))
var transformação = dinheiro / 5.40
document.write(`Com R$ ${dinheiro} você compra US$ ${(transformação.toFixed(2))}.`)