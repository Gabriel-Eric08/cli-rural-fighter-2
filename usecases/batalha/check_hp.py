def checar_vida(inimigo):
            if inimigo["vida"] > 0:
                return True
            else:
                inimigo["ativo"]=0
                print(f'{inimigo["nome"]} foi derrotado!')
                return False