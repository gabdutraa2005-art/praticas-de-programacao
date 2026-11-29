var largura = Number (window.prompt('Qual largura?'))
var altura = Number (window.prompt('Qual altura?'))
var area = largura * altura
var tinta = area / 2
document.write(`A parede tem a area de ${(area.toFixed(2))} m² e você vai precisar de ${tinta} litros de tinta.`)