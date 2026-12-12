# -*- coding: utf-8 -*-
"""Tests de depart : ne couvrent que le cas nominal (defaut volontaire)."""
from dshdemo.calc import clamp, mediane, moyenne


def test_moyenne_nominale():
    assert moyenne([1, 2, 3]) == 2.0


def test_mediane_paire_et_impaire():
    assert mediane([3, 1, 2]) == 2
    assert mediane([1, 2, 3, 4]) == 2.5


def test_clamp():
    assert clamp(5, 0, 3) == 3
    assert clamp(-1, 0, 3) == 0
