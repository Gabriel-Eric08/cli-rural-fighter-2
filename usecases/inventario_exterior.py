import random


def mostrar_inventario_exterior(meu_personagem):
    print("\nINVENTÁRIO EXTERNO")
    print("[1] Equipar Strogonoff do RU (+15% dano)")
    print("[2] Equipar Buff de cálculo (+20 de vida)")
    print("[3] Equipar Buff de estatística (+20% crítico)")
    print("[4] Equipar Café do vivência (vida drenada em dano)")
    print("[5] Remover buff")
    print("[6] Voltar")

    try:
        escolha = int(input("Escolha uma opção: "))
    except ValueError:
        print("Escolha inválida.")
        return

    if escolha == 1:
        if meu_personagem.get("buff_ativo"):
            print("Você já possui um buff ativo. Remova-o antes de equipar outro.")
            return
        if meu_personagem.get("itens", {}).get("strogonoff", 0) <= 0:
            print("Você não possui o item Strogonoff do RU.")
            return
        meu_personagem["buff_ativo"] = "strogonoff"
        print("Strogonoff do RU equipado. O poder do RU agora corre nas suas veias.")
    elif escolha == 2:
        if meu_personagem.get("buff_ativo"):
            print("Você já possui um buff ativo. Remova-o antes de equipar outro.")
            return
        if meu_personagem.get("itens", {}).get("calculo", 0) <= 0:
            print("Você não possui o Buff de cálculo.")
            return
        meu_personagem["buff_ativo"] = "calculo"
        print("Buff de cálculo equipado. Agora você tem mais resistência que a lista de presença da faculdade.")
    elif escolha == 3:
        if meu_personagem.get("buff_ativo"):
            print("Você já possui um buff ativo. Remova-o antes de equipar outro.")
            return
        if meu_personagem.get("itens", {}).get("estatistica", 0) <= 0:
            print("Você não possui o Buff de estatística.")
            return
        meu_personagem["buff_ativo"] = "estatistica"
        print("Buff de estatística equipado. Seu golpe agora tem mais precisão que a prova de cálculo.")
    elif escolha == 4:
        if meu_personagem.get("buff_ativo"):
            print("Você já possui um buff ativo. Remova-o antes de equipar outro.")
            return
        if meu_personagem.get("itens", {}).get("cafe", 0) <= 0:
            print("Você não possui o Café do vivência.")
            return
        meu_personagem["buff_ativo"] = "cafe"
        print("Café do vivência equipado. O sonho de sobreviver à madrugada e ao campus continua.")
    elif escolha == 5:
        meu_personagem["buff_ativo"] = None
        print("Buff removido. O campus voltou a ser um lugar normal.")
    elif escolha == 6:
        print("Você voltou ao menu.")
    else:
        print("Opção inválida.")


def conceder_item_passivo(meu_personagem):
    itens = ["strogonoff", "calculo", "estatistica", "cafe"]
    if meu_personagem.get("buff_ativo"):
        meu_personagem["buff_ativo"] = None

    if random.random() < 0.4:
        item = random.choice(itens)
        meu_personagem.setdefault("itens", {})[item] = meu_personagem.setdefault("itens", {}).get(item, 0) + 1
        mensagens = {
            "strogonoff": "Você encontrou um Strogonoff do RU! O cheiro de campus e de sobrevivência está no ar.",
            "calculo": "Você ganhou um Buff de cálculo! Agora até a sua resistência faz conta.",
            "estatistica": "Você recebeu um Buff de estatística! O universo resolveu te dar uma chance extra.",
            "cafe": "Você pegou um Café do vivência! A energia do campus finalmente te escolheu."
        }
        print(mensagens[item])


def perder_item_passivo(meu_personagem):
    meu_personagem["buff_ativo"] = None
    print("Seu item passivo foi removido após a derrota. Parece que o campus não quis te dar um segundo round.")
