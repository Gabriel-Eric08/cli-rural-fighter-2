from usecases.batalha.pick_enemy import pick_enemy
from usecases.batalha.menu_batalha import menu_batalha
from usecases.batalha.atacar import atacar
from usecases.batalha.check_hp import checar_vida
from utils.limpar_tela import limpar_tela


def batalhar(meu_personagem):
    inimigo = pick_enemy()
    if inimigo is None:
        print("Não há inimigos ativos no momento.")
        return

    print(f"\nVocê se depara com {inimigo['nome']}!")
    print(f"História: {inimigo.get('historia', 'Sem história registrada para este oponente.')}")
    print(f"Vida do inimigo: {inimigo['vida']}")
    print(f"Vida do seu personagem: {meu_personagem['vida']}")

    em_batalha = True
    while em_batalha:
        if not checar_vida(meu_personagem):
            print("Você foi derrotado.")
            break
        if not checar_vida(inimigo):
            print("Você venceu a batalha!")
            break

        decisao = menu_batalha(meu_personagem, inimigo)
        if decisao == 1:
            limpar_tela()
            atacar(meu_personagem, inimigo)
            if not meu_personagem.get("ativo", 1) or not inimigo.get("ativo", 1):
                em_batalha = False
        elif decisao == 2:
            limpar_tela()
            print("Uso de item ainda não implementado")
        elif decisao == 3:
            limpar_tela()
            print("Você desistiu da batalha.")
            em_batalha = False
        else:
            limpar_tela()
            print("Opção inválida.")