from utils.limpar_tela import limpar_tela

def mostrar_status_usecase(nome, classe, ataque, defesa, vida):
    limpar_tela()
    print(f"--- STATUS DE {nome.upper()} ---")
    print(f"Classe: {classe}")
    print(f"Poder de Ataque: {ataque}")
    print(f"Poder de Defesa: {defesa}")
    print(f"Vida: {vida}")
    input("\nPressione Enter para voltar ao menu...")
    limpar_tela()
