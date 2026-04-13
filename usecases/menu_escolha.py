def menu_escolha_usecase():
    print("\nO que deseja fazer agora?")
    print("[1] Ver guia completo do jogo")
    print("[2] Ver status do personagem")
    print("[3] Abrir inventário (Em breve)")
    print("[4] Enfrentar próximo oponente (Em breve)")
    try:
        return int(input("Digite a opção: "))
    except ValueError:
        return 0