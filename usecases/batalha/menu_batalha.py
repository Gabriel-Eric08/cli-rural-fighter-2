def menu_batalha(meu_personagem, inimigo):
    print("VOCÊ ESTÁ EM BATALHA, FAÇA SUA ESCOLHA!!\n")
    print(f"{meu_personagem['nome']} | Vida: {meu_personagem['vida']}")
    print(f"{inimigo['nome']} | Vida: {inimigo['vida']}\n")
    print("[1] Atacar   [2] Usar item   [3] Desistir")
    decisao = int(input("Digite sua escolha: "))
    return decisao