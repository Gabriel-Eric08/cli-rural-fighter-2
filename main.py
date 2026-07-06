import os, random
from entities.dict_inimigos import dict_bosses
from typing import Dict
from usecases.retorna_historia import retorna_historia_usecase
from usecases.guia_completo import guia_completo_usecase
from usecases.mostrar_status import mostrar_status_usecase
from usecases.menu_escolha import menu_escolha_usecase
from utils.limpar_tela import limpar_tela
from usecases.batalha.batalhar import batalhar
from usecases.inventario_exterior import mostrar_inventario_exterior
# Usar a função `batalhar` importada de `usecases.batalha.batalhar`
def inicio():
    # Dados dos Oponentes
    personagens = dict_bosses

    print("Seja bem-vindo ao Rural Fighter 2!")
    print("Uma jornada épica dentro do campus da UFRPE.\n")
    meu_nome = input("Nome do seu personagem: ")
    
    limpar_tela()
    print(f"Perfeito! Agora, a qual classe {meu_nome} pertence?")
    print("[1] Guerreiro | [2] Arqueiro | [3] Mago")
    
    opcao = int(input("Escolha o número da classe: "))
    
    # Definição de atributos (ataque, defesa, vida)
    if opcao == 1:
        minha_classe = "Guerreiro"
        meu_ataque, minha_defesa, minha_vida = 18, 11, 95
    elif opcao == 2:
        minha_classe = "Arqueiro"
        meu_ataque, minha_defesa, minha_vida = 25, 7, 85
    else:
        minha_classe = "Mago"
        meu_ataque, minha_defesa, minha_vida = 22, 11, 80

    print(f"\nHmm... então você é um {minha_classe}. Boa sorte na Rural!")

    meu_personagem = {
        "nome":meu_nome,
        "ataque":meu_ataque,
        "defesa":minha_defesa,
        "vida":minha_vida,
        "vida_max":minha_vida,
        "itens": {
            "poções": 2,
            "buff_dano": 1
        },
        "buff_ativo": None
    }
    # Loop principal
    while True:
        opcao_menu = menu_escolha_usecase()
        
        if opcao_menu == 1:
            guia_completo_usecase()
        elif opcao_menu == 2:
            mostrar_status_usecase(meu_nome, minha_classe, meu_ataque, minha_defesa, minha_vida)
        elif opcao_menu == 3:
            limpar_tela()
            mostrar_inventario_exterior(meu_personagem)
        elif opcao_menu == 4:
            batalhar(meu_personagem)
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    inicio()