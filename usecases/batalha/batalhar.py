from usecases.batalha.pick_enemy import pick_enemy
from usecases.batalha.menu_batalha import menu_batalha
from usecases.batalha.atacar import atacar
from usecases.batalha.check_hp import checar_vida
from usecases.inventario import mostrar_inventario
from usecases.inventario_exterior import conceder_item_passivo, perder_item_passivo
from usecases.retorna_historia import retorna_historia_usecase
from utils.limpar_tela import limpar_tela


def batalhar(meu_personagem):
    inimigo = pick_enemy()
    if inimigo is None:
        print("Não há inimigos ativos no momento.")
        return

    historia_inimigo = retorna_historia_usecase(inimigo['nome'])

    print(f"\nVocê se depara com {inimigo['nome']}!")
    print(f"História: {historia_inimigo}")
    print(f"Vida do inimigo: {inimigo['vida']}")
    print(f"Vida do seu personagem: {meu_personagem['vida']}")

    em_batalha = True
    while em_batalha:
        if not checar_vida(meu_personagem):
            print("Você foi derrotado.")
            perder_item_passivo(meu_personagem)
            meu_personagem["vida"] = meu_personagem.get("vida_max", 100)
            break
        if not checar_vida(inimigo):
            print("Você venceu a batalha!")
            conceder_item_passivo(meu_personagem)
            meu_personagem["vida"] = meu_personagem.get("vida_max", 100)
            break

        decisao = menu_batalha(meu_personagem, inimigo)
        if decisao == 1:
            limpar_tela()
            atacar(meu_personagem, inimigo)
            if not checar_vida(meu_personagem) or not checar_vida(inimigo):
                meu_personagem["vida"] = meu_personagem.get("vida_max", 100)
                em_batalha = False
        elif decisao == 2:
            limpar_tela()
            mostrar_inventario(meu_personagem)
        elif decisao == 3:
            limpar_tela()
            print("Você desistiu da batalha.")
            em_batalha = False
        else:
            limpar_tela()
            print("Opção inválida.")

    meu_personagem["vida"] = meu_personagem.get("vida_max", 100)
    vida_total_inimigo = inimigo.get("vida_max", inimigo.get("vida", 80))
    inimigo["vida"] = max(1, int(vida_total_inimigo * 0.6))