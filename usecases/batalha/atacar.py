from usecases.batalha.check_hp import checar_vida
import random
from utils.limpar_tela import limpar_tela


def atacar(meu_personagem, inimigo):
    nome = meu_personagem.get("nome", "Herói")
    meu_ataque = meu_personagem.get("ataque", 0)
    if meu_personagem.get("buff_ativo") == "strogonoff":
        meu_ataque = int(meu_ataque * 1.15)
    if meu_personagem.get("buff_ativo") == "calculo":
        meu_personagem["vida_max"] = meu_personagem.get("vida_max", 100) + 20
        meu_personagem["vida"] = min(meu_personagem.get("vida_max", 100), meu_personagem.get("vida", 0) + 20)
    nome_inimigo = inimigo.get("nome", "Inimigo")

    if not checar_vida(meu_personagem):
        return
    if not checar_vida(inimigo):
        return

    print(f'{nome} ataca {nome_inimigo}!!')

    acerto = random.randint(0, 10)
    critico = False
    if meu_personagem.get("buff_ativo") == "estatistica":
        critico = random.random() < 0.2

    if acerto == 0:
        print(f'{nome} erra o ataque')
    else:
        if acerto < 6:
            dano = max(0, meu_ataque - (5 - acerto))
        elif acerto < 10:
            dano = meu_ataque + (acerto - 5)
        else:
            dano = meu_ataque + 7

        if critico:
            dano = int(dano * 1.5)
            print("CRÍTICO!")

        if meu_personagem.get("buff_ativo") == "cafe" and dano > 0:
            cura = min(meu_personagem.get("vida_max", 100), meu_personagem.get("vida", 0) + int(dano * 0.3))
            meu_personagem["vida"] = cura
            print(f"Café do vivência: você recuperou {int(dano * 0.3)} de vida.")

        inimigo["vida"] = inimigo.get("vida", 0) - dano
        if checar_vida(inimigo):
            print(f'{nome} acerta o ataque! {nome_inimigo} recebe {dano} de dano.')
            print(f'{nome_inimigo} fica com {inimigo["vida"]} de vida')

    if not checar_vida(inimigo):
        return

    print(f'{nome_inimigo} contra-ataca!')
    acerto_inimigo = random.randint(0, 10)

    if acerto_inimigo == 0:
        print(f'{nome_inimigo} erra o contra-ataque')
        return

    if acerto_inimigo < 6:
        dano_inimigo = max(0, inimigo.get("ataque", 0) - (5 - acerto_inimigo))
    elif acerto_inimigo < 10:
        dano_inimigo = inimigo.get("ataque", 0) + (acerto_inimigo - 5)
    else:
        dano_inimigo = inimigo.get("ataque", 0) + 7

    meu_personagem["vida"] = meu_personagem.get("vida", 0) - dano_inimigo
    if checar_vida(meu_personagem):
        print(f'{nome_inimigo} acerta o contra-ataque! {nome} recebe {dano_inimigo} de dano.')
        print(f'{nome} fica com {meu_personagem["vida"]} de vida')

    input("Pressione Enter para continuar...")
    limpar_tela()