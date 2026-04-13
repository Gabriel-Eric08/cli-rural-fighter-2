def retorna_historia_usecase(nome):
    historias = {
        "Felipe Rolim": "Felipe Rolim é um professor lendário da Rural, conhecido por andar sempre com um apagador na mão...",
        "Camaragibe Macaxeira": "O Camaragibe Macaxeira é um dos desafios mais temidos. Sempre cabe mais um!",
        "Rosal": "Rosal é imprevisível. Em um momento explica, no outro está cantando ou dançando!",
        "Fila do RU": "Uma entidade misteriosa que cresce perto do almoço. Exige paciência infinita.",
        "Matilha da Rural": "Cachorros guardiões do campus. Ganhar a confiança deles dá sorte nas provas.",
        "SIGAA": "O antigo sistema. Em dias de matrícula, a batalha contra o carregamento é épica.",
        "Circular": "O transporte que só aparece quando você desiste e decide ir andando.",
        "Gatarrada da Rural": "Observadores silenciosos. Um carinho neles melhora o humor do dia.",
        "Periodo de Matricula": "Um evento temido. Sobreviver a ele exige estratégia para não ser indeferido.",
        "Nobre Sabor": "A responsável pelo RU. Tem o poder absoluto sobre o humor do campus."
    }
    return historias.get(nome, "História desconhecida.")