var preço = Number(window.prompt('Qual preço do seu item?'))
var desconto = preço * 5 / 100
document.write(`O seu produto custava ${preço}, com o desconto de 5%, ele vai ficar por ${(preço - desconto).toFixed(2)} `)