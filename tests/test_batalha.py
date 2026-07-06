import unittest
from unittest.mock import patch

from usecases.batalha.atacar import atacar
from usecases.batalha.check_hp import checar_vida


class DummyInput:
    def __init__(self, response=""):
        self.response = response

    def __call__(self, *args, **kwargs):
        return self.response


class BatalhaTests(unittest.TestCase):
    def test_atacar_reduz_vida_do_jogador_e_do_inimigo(self):
        meu_personagem = {"nome": "Heroi", "ataque": 20, "defesa": 5, "vida": 100, "ativo": 1}
        inimigo = {"nome": "Inimigo", "ataque": 15, "defesa": 3, "vida": 80, "ativo": 1}

        with patch("usecases.batalha.atacar.random.randint", side_effect=[10, 10]), patch("builtins.input", DummyInput()):
            atacar(meu_personagem, inimigo)

        self.assertLess(inimigo["vida"], 80)
        self.assertLess(meu_personagem["vida"], 100)

    def test_checar_vida_desativa_personagem_quando_vida_zerada(self):
        personagem = {"nome": "Heroi", "vida": 0, "ativo": 1}

        resultado = checar_vida(personagem)

        self.assertFalse(resultado)
        self.assertEqual(personagem["ativo"], 0)


if __name__ == "__main__":
    unittest.main()
