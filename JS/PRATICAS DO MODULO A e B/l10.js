var num = Number (window.prompt('Digite o seu numero:'))
var tipo = num % 2 == 0 ? 'par' : 'impar'
document.write(`O ${num} é ${tipo}`)