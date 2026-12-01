import unittest
from corrige import corrigir
class TestCorrigir(unittest.TestCase):
    def test_total(self): self.assertEqual(corrigir('A B','a b')['percentual'],100)
    def test_parcial(self): self.assertEqual(corrigir('A B C','A D C'),{'total':3,'acertos':2,'erros':[2],'percentual':66.67})
    def test_zero(self): self.assertEqual(corrigir('A','B')['acertos'],0)
    def test_tamanho(self):
        with self.assertRaises(ValueError): corrigir('A B','A')
    def test_invalido(self):
        with self.assertRaises(ValueError): corrigir('A','Z')
    def test_vazio(self):
        with self.assertRaises(ValueError): corrigir('','')
if __name__=='__main__': unittest.main()
