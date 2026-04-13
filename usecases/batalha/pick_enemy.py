from entities.dict_inimigos import dict_bosses

def pick_enemy():
    inimigos = dict_bosses
    inimigo = None
    for i in inimigos:
        if i["ativo"] == 1:
            inimigo = i
            break
    return inimigo