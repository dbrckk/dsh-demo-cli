# -*- coding: utf-8 -*-
"""Calculs statistiques minimaux (depot de demonstration DSH)."""
from __future__ import annotations

from typing import Iterable, Sequence


def moyenne(values: Sequence[float]) -> float:
    """Moyenne arithmetique des valeurs.

    Leve ValueError si la sequence est vide (plutot que ZeroDivisionError) :
    l'appelant sait ainsi qu'il s'agit d'une entree invalide, sans avoir a
    deviner le type d'exception d'une division.
    """
    if not values:
        raise ValueError("moyenne: sequence vide")
    total = 0.0
    for v in values:
        total += v
    return total / len(values)


def mediane(values: Sequence[float]) -> float:
    """Mediane des valeurs."""
    ordered = sorted(values)
    n = len(ordered)
    mid = n // 2
    if n % 2:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2


def clamp(value: float, low: float, high: float) -> float:
    """Borne value dans [low, high]."""
    if low > high:
        raise ValueError("low doit etre <= high")
    return max(low, min(high, value))


def etendue(values: Iterable[float]) -> float:
    """Ecart entre max et min."""
    seq = list(values)
    return max(seq) - min(seq)
