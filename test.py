"""Tests basicos para randompro."""

import pytest
from randompro import CuadradoMedio, CongruenciaLineal

# -- CuadradoMedio ----------------------------------------------------------

class TestCuadradoMedio:

    def test_random_range(self):
        cm = CuadradoMedio(seed=675248)
        for _ in range(50):
            r = cm.random()
            assert 0.0 <= r < 1.0

    def test_randint_range(self):
        cm = CuadradoMedio(seed=123456)
        for _ in range(100):
            n = cm.randint(1, 10)
            assert 1 <= n <= 10

    def test_sample_length(self):
        cm = CuadradoMedio(seed=111111)
        s = cm.sample(20)
        assert len(s) == 20

    def test_reproducible_with_same_seed(self):
        cm1 = CuadradoMedio(seed=999999)
        cm2 = CuadradoMedio(seed=999999)
        assert [cm1.random() for _ in range(10)] == [cm2.random() for _ in range(10)]

    def test_reset(self):
        cm = CuadradoMedio(seed=500000)
        first_run = cm.sample(5)
        cm.reset(seed=500000)
        second_run = cm.sample(5)
        assert first_run == second_run

    def test_invalid_digits(self):
        with pytest.raises(ValueError):
            CuadradoMedio(digits=1)
        with pytest.raises(ValueError):
            CuadradoMedio(digits=11)

    def test_state_property(self):
        cm = CuadradoMedio(seed=123456)
        cm.random()
        assert isinstance(cm.state, int)

# -- CongruenciaLineal ------------------------------------------------------

class TestCongruenciaLineal:

    def test_random_range(self):
        lcg = CongruenciaLineal(seed=12345)
        for _ in range(50):
            r = lcg.random()
            assert 0.0 <= r < 1.0

    def test_randint_range(self):
        lcg = CongruenciaLineal(seed=42)
        for _ in range(100):
            n = lcg.randint(1, 6)
            assert 1 <= n <= 6

    def test_sample_length(self):
        lcg = CongruenciaLineal(seed=7)
        s = lcg.sample(15)
        assert len(s) == 15

    def test_reproducible_with_same_seed(self):
        lcg1 = CongruenciaLineal(seed=99999)
        lcg2 = CongruenciaLineal(seed=99999)
        assert [lcg1.random() for _ in range(10)] == [lcg2.random() for _ in range(10)]

    def test_lcg_formula(self):
        """Verifica manualmente: X1 = (a*X0 + c) mod m"""
        seed, a, c, m = 1, 1664525, 1013904223, 2**32
        lcg = CongruenciaLineal(seed=seed, a=a, c=c, m=m)
        lcg._next_raw()
        expected = (a * seed + c) % m
        assert lcg.state == expected

    def test_reset(self):
        lcg = CongruenciaLineal(seed=54321)
        first_run = lcg.sample(5)
        lcg.reset(seed=54321)
        second_run = lcg.sample(5)
        assert first_run == second_run

    def test_invalid_params(self):
        with pytest.raises(ValueError):
            CongruenciaLineal(m=0)
        with pytest.raises(ValueError):
            CongruenciaLineal(a=0)
        with pytest.raises(ValueError):
            CongruenciaLineal(c=-1)

    def test_state_property(self):
        lcg = CongruenciaLineal(seed=1000)
        lcg.random()
        assert isinstance(lcg.state, int)
