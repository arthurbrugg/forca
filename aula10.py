palavra_secreta = "relogio"
letras_acertadas = []
tentativas = 6

for letras in palavra_secreta:
    letras_acertadas.append('_')

while tentativas > 0 and '_' in letras_acertadas:
    palpite = input('Chuta uma letra: ').lower()
    if palpite in palavra_secreta:
        posicao = 0
        for letra in palavra_secreta:
            if palpite == letra:
                letras_acertadas[posicao] = letra
            posicao += 1
    else:
        tentativas -= 1
        print(f'Você tem {tentativas} tentativas restantes')
    print(' '.join(letras_acertadas))
if '_' not in letras_acertadas:
    print('Parabéns, você ganhou')
else:
    print(f'Perdeu, a letra era {palavra_secreta}')