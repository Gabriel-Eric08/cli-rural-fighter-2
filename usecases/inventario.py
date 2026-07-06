def mostrar_inventario(meu_personagem):
    print("\nINVENTÁRIO")
    print("[1] Poção de cura")
    print("[2] Voltar")

    try:
        escolha = int(input("Escolha um item: "))
    except ValueError:
        print("Escolha inválida.")
        return False

    if escolha == 1:
        return usar_poção(meu_personagem)
    elif escolha == 2:
        print("Você voltou ao combate.")
        return False
    else:
        print("Item inválido.")
        return False


def usar_poção(meu_personagem):
    poções = meu_personagem.get("itens", {}).get("poções", 0)
    if poções <= 0:
        print("Você não tem poções de cura.")
        return False

    vida_maxima = meu_personagem.get("vida_max", 100)
    vida_atual = meu_personagem.get("vida", 0)
    cura = min(35, vida_maxima - vida_atual)

    meu_personagem["vida"] = min(vida_maxima, vida_atual + cura)
    meu_personagem["itens"]["poções"] -= 1
    print(f"Você usou uma poção de cura e recuperou {cura} de vida.")
    print(f"Vida atual: {meu_personagem['vida']}")
    return True
