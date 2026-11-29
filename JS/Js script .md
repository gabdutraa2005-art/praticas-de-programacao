FONTES - ECMA E MOZILLA
no JS usamos // para comentario e uma unica linha
/* delimitada o comentarios
null- nula 

comentario em html é <!-- isso é um comentario-->

cometario em css - /* isso e uma comentario */

identificador = letra,$ ou _
não pode começar com numero
podem usar letras ou numero
pode usar acentos ou simbolos
nao pode ter espaço
nao podem ser palavras reservadas

Dicas para variavies
Maisculo e minusculo faz diferença
tente usar nome coerente para variaiveis

tipos primitivos
Number- Numeros
bolean- True or False
string- Objetos
typeof- tipo de= ele vai tar o tipo de primitivo da var

Manipulando dados
+ concatenação
Number.parseInt(n)- numero inteiro ou real
Number.parseFloat(n)- vai ser numero com virgula
Number- a stack mesmo vai ver oque é ela vai fazer a conversão
String(n)- vai gerar uma string na var
n.toString(n)
${s}- usa template de string 
s.length- qunatos caracteres tem a string
s.toUpperCase()- tudo para maisculo
s.toLowerCase()- Tudo para minusculo
(n).toFixed(2)- vai formatar o valor da var
(n).toLocaleString('pt-BR',{style: 'currency', 'currency': 'BRL'})

operados-
aritmeticos-
5 + 2= 7
5 - 2= 3
5 * 2= 10
5 / 2= 2,5- divisão real
5 % 2 = 1 - resto da divisão inteira
5 ** 2 = 25 - potencia

preferencia
5 + 3 / 2 = ele primeiro vai fazer a divisão e depois a soma
ordem de precedencia
()
**
* / %
+ - 

atribuição-
auto atribução
var n= 3
n = n + 4
n = n - 4
pode usar todos os operadores
simplificada
n += 4 vai substituir o n = n + pode ser usados com o resto de operadores também

incremento-
var x = 5
x = x + 1
x = x - 1
x += 1
aqui ficaria como o incremento
x --
x ++

relacionais-
> - maior 5 > 2 = True
< - menor 7 < 4 = False
>= - maior ou igual 8 >= 8 =True
<= menor ou igual 9 <= 7 = False
== - igualdade 5 == 5 - Tue
!= não igual 4 != 4 False

ex-
preço >= 200.50 
idade <= 18
curso =  "Java script"
n1 != n2

identidade
5 == 5 - True
5 == '5'- True
5 === '5' - False //e identico ao 5 do input?
5 === 5 - True // mesma coisa de cima

logicos-
!- smepre que aparece e negação
depois da ! sempre fica True or False

&& - conjunção
somente ce tiver dois verdadeiros
true && true - true
false && false - false
false && true - false
true && false -  false

|| - disjunção
operador binario
ce tive um verdadeiro, sempre vai dar verdadeiro
true || true - true
false || false - false
false || true - true
true || false -  true

ex-
idade >= 15 && idade <=17 // a idade estra dentro de 15 e 17?
estado == "RJ" || estado == 'SP' //o estado e RJ Ou SP?
salario > 1500 && sexo != "M" //o salario e acima dos 1500 e não homem?

precedencia
() ** / ... aritemetico
> < >= não tem ordem, que aparece primeiro relacional
! logicos
&&
||

ternarios-
teste?true:false
media >= 7 ? 'Aprovado' : 'reprovado'
var x = 8
var res = x % 2 == 0 ? 5: 9
var idade = 19
var r = idade >=18? 'maior': 'menor'