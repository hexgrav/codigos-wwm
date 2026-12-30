# Códigos WWM — HexLab

Painel futurista pra copiar os códigos de **Where Winds Meet** um a um:
contador no topo, botão grande **COPIAR PRÓXIMO**, vermelho = falta,
verde = já foi, e o progresso fica salvo no navegador de cada pessoa.

## Como usar
Abra a página (GitHub Pages), clique em **COPIAR PRÓXIMO CÓDIGO** e cole no
jogo em Configurações > Outro > Exchange Code. Repita.

## Botão ATUALIZAR
A lista vive em `codigos.json` neste repositório e é regravada sozinha a cada
6 horas por um GitHub Action que lê https://codes.yar.gg/ (fonte indicada
pelo Lucas). O botão **⟳ ATUALIZAR** da página busca esse arquivo — ninguém
precisa baixar zip de novo. (Busca direta do navegador no codes.yar.gg é
bloqueada por CORS; por isso a lista passa pelo repositório.)

Código que o jogo recusar pode ter expirado ou já ter sido usado na conta —
a fonte lista os ativos, mas não garante validade individual.

Feito pela HexLab ⬡
