from usecases.batalha.pick_enemy import pick_enemy
from usecases.batalha.menu_batalha import menu_batalha
from usecases.batalha.atacar import atacar
import random


def batalhar(meu_personagem):
    inimigo = pick_enemy()
    if inimigo is None:
        print("Não há inimigos ativos no momento.")
        return

    em_batalha = True
    while em_batalha:
        decisao = menu_batalha()
        if decisao == 1:
            atacar(meu_personagem, inimigo)
            # se o inimigo foi marcado como inativo, encerra
            if not inimigo.get("ativo", 1):
                em_batalha = False
        elif decisao == 2:
            print("Uso de item ainda não implementado")
        elif decisao == 3:
            print("Você desistiu da batalha.")
            em_batalha = False
        else:
            print("Opção inválida.")