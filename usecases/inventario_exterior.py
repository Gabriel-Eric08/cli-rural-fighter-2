def mostrar_inventario_exterior(meu_personagem):
    print("\nINVENTÁRIO EXTERNO")
    print("[1] Equipar buff de dano (+20% de ataque)")
    print("[2] Remover buff")
    print("[3] Voltar")

    try:
        escolha = int(input("Escolha uma opção: "))
    except ValueError:
        print("Escolha inválida.")
        return

    if escolha == 1:
        if meu_personagem.get("buff_ativo"):
            print("Você já possui um buff ativo. Remova-o antes de equipar outro.")
            return

        if meu_personagem.get("itens", {}).get("buff_dano", 0) <= 0:
            print("Você não possui o item de buff de dano.")
            return

        meu_personagem["buff_ativo"] = "dano"
        print("Buff de dano equipado.")
    elif escolha == 2:
        meu_personagem["buff_ativo"] = None
        print("Buff removido.")
    elif escolha == 3:
        print("Você voltou ao menu.")
    else:
        print("Opção inválida.")
