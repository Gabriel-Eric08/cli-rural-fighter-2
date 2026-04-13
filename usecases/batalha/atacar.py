from usecases.batalha.check_hp import checar_vida
import random

def atacar(meu_personagem, inimigo):
    nome = meu_personagem.get("nome", "Herói")
    meu_ataque = meu_personagem.get("ataque", 0)
    nome_inimigo = inimigo.get("nome", "Inimigo")
    print(f'{nome} ataca {nome_inimigo}!!')

    # só tenta atacar se o inimigo ainda estiver vivo
    if not checar_vida(inimigo):
        return

    acerto = random.randint(0,10)

    if acerto == 0:
        print(f'{nome} erra o ataque')
        return
    elif acerto < 6:
        dano = meu_ataque - (5 - acerto)
    elif acerto < 10:
        dano = meu_ataque + (acerto - 5)
    else:
        dano = meu_ataque + 7

    # aplica dano ao dicionário do inimigo
    inimigo["vida"] = inimigo.get("vida", 0) - dano
    if checar_vida(inimigo):
        print(f'{nome} acerta o ataque! {nome_inimigo} recebe {dano} de dano.')
        print(f'{nome_inimigo} fica com {inimigo["vida"]} de vida')
    # se morrer, checar_vida já seta "ativo" e imprime derrota