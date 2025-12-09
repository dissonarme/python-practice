frase = 'Riqueza, fama, poder... O homem que tinha tudo, tudo que este mundo, '\
        'tinha para oferecer. O Rei dos Piratas, Gold Roger, antes de ser executado, '\
        'suas últimas palavras levaram multidões aos mares: "Meu tesouro? Se vocês '\
        'quiserem, eu deixo vocês pegarem. Procurem-no. É tudo que este mundo tem a '\
        'oferecer!'

# variáveis definidas fora do loop
i = 0
letra = 0
quantidade = 0
# loop while continua enquanto o índice for menor que o tamanho da frase
while i < len(frase):
# índice armazenado em uma variável para contagem
    letra_atual = frase[i]
# condição para que o espaços não sejam considerados dentro do loop
    if letra_atual == ' ':
        i += 1
        continue
# contagem armazenada em uma variável
    quantidade_atual = frase.count(letra_atual)
# condição para atualizar os valores das variáveis iniciais (troca dos valores menores pelos maiores)
    if quantidade < quantidade_atual:
        letra = letra_atual
        quantidade = quantidade_atual
# operação que se repete enquanto condição do loop for True
    i += 1
# terminal mostrará o resultado apenas ao finalizar o loop while
print(f'A letra que que mais apareceu foi "{letra}", que apareceu {quantidade}')

# atenção aos espaços no início de cada linha para que condições estejam definidas corretamente 
