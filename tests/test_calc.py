# -*- coding: utf-8 -*-
"""Tests de dshdemo.calc : cas nominal + cas limites (AC-02)."""
import pytest

from dshdemo.calc import clamp, etendue, mediane, moyenne


def test_moyenne_nominale():
    assert moyenne([1, 2, 3]) == 2.0


def test_moyenne_sequence_vide_leve_valueerror():
    """AC-01/AC-02 : entree vide => ValueError explicite, pas ZeroDivisionError."""
    with pytest.raises(ValueError, match="sequence vide"):
        moyenne([])


def test_mediane_paire_et_impaire():
    assert mediane([3, 1, 2]) == 2
    assert mediane([1, 2, 3, 4]) == 2.5


def test_mediane_un_seul_element():
    assert mediane([7]) == 7


def test_clamp():
    assert clamp(5, 0, 3) == 3
    assert clamp(-1, 0, 3) == 0


def test_clamp_bornes_inversees_leve_valueerror():
    with pytest.raises(ValueError):
        clamp(1, 5, 0)


def test_etendue_un_element():
    assert etendue([4]) == 0


def test_etendue():
    assert etendue([2, 9, 4]) == 7

