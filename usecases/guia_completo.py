from utils.limpar_tela import limpar_tela

def guia_completo_usecase():
    limpar_tela()
    print("GUIA COMPLETO RURAL FIGHTER 2\n" + "-"*12)
    print("[1] Turnos: Ataque, item ou habilidade.")
    print("[2] Ataques: Baseado no seu poder. Pode haver crítico ou erro.")
    print("[3] Consumir Itens: Buffs de dano, defesa ou cura.")
    print("[4] Habilidades: Ações especiais com efeitos diretos.")
    input("\nPressione Enter para voltar ao menu...")
    limpar_tela()