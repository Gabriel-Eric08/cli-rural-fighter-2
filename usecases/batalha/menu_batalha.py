def menu_batalha(meu_personagem, inimigo):
    print("VOCÊ ESTÁ EM BATALHA, FAÇA SUA ESCOLHA!!\n")
    print(f"{meu_personagem['nome']} | Vida: {meu_personagem['vida']}")
    print(f"{inimigo['nome']} | Vida: {inimigo['vida']}\n")
    print("[1] Atacar   [2] Usar item   [3] Desistir")

    try:
        decisao = input("Digite sua escolha: ").strip()
        if decisao == "":
            print("Nenhuma opção foi informada. Tente novamente.")
            return 0
        return int(decisao)
    except ValueError:
        print("Opção inválida. Digite 1, 2 ou 3.")
        return 0