import unittest
from unittest.mock import patch

from usecases.batalha.atacar import atacar
from usecases.batalha.batalhar import batalhar
from usecases.batalha.check_hp import checar_vida
from usecases.inventario_exterior import conceder_item_passivo, perder_item_passivo
from usecases.retorna_historia import retorna_historia_usecase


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

    def test_batalhar_restaura_vida_do_personagem_ao_finalizar(self):
        meu_personagem = {"nome": "Heroi", "ataque": 20, "defesa": 5, "vida": 40, "vida_max": 100, "ativo": 1}
        inimigo = {"nome": "Felipe Rolim", "ataque": 15, "defesa": 3, "vida": 80, "ativo": 1}

        with patch("usecases.batalha.batalhar.pick_enemy", return_value=inimigo), patch("usecases.batalha.batalhar.menu_batalha", return_value=3):
            batalhar(meu_personagem)

        self.assertEqual(meu_personagem["vida"], 100)

    def test_retorna_historia_usecase_retorna_historia_do_inimigo(self):
        historia = retorna_historia_usecase("Felipe Rolim")

        self.assertIn("Felipe Rolim", historia)

    def test_conceder_item_passivo_so_acontece_apos_vitoria(self):
        personagem = {"nome": "Heroi", "itens": {}, "buff_ativo": None}
        with patch("usecases.inventario_exterior.random.random", return_value=0.2):
            conceder_item_passivo(personagem)

        self.assertIn("itens", personagem)
        self.assertTrue(any(personagem["itens"].values()))

    def test_perder_item_passivo_remove_buff_ativo(self):
        personagem = {"nome": "Heroi", "buff_ativo": "strogonoff"}

        perder_item_passivo(personagem)

        self.assertIsNone(personagem["buff_ativo"])

    def test_batalhar_nao_encerra_apos_atacar_em_novo_inimigo(self):
        meu_personagem = {"nome": "Heroi", "ataque": 20, "defesa": 5, "vida": 40, "vida_max": 100, "ativo": 0}
        inimigo = {"nome": "Felipe Rolim", "ataque": 15, "defesa": 3, "vida": 80, "ativo": 1}

        with patch("usecases.batalha.batalhar.pick_enemy", return_value=inimigo), patch("usecases.batalha.batalhar.menu_batalha", side_effect=[1, 3]) as menu_mock, patch("usecases.batalha.batalhar.atacar"):
            batalhar(meu_personagem)

        self.assertEqual(menu_mock.call_count, 2)

    def test_batalhar_restaura_vida_do_inimigo_parcialmente_ao_finalizar(self):
        meu_personagem = {"nome": "Heroi", "ataque": 20, "defesa": 5, "vida": 40, "vida_max": 100, "ativo": 1}
        inimigo = {"nome": "Felipe Rolim", "ataque": 15, "defesa": 3, "vida": 20, "ativo": 1}

        with patch("usecases.batalha.batalhar.pick_enemy", return_value=inimigo), patch("usecases.batalha.batalhar.menu_batalha", return_value=3):
            batalhar(meu_personagem)

        self.assertGreater(inimigo["vida"], 0)
        self.assertLess(inimigo["vida"], 80)


if __name__ == "__main__":
    unittest.main()
