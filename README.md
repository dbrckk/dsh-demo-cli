# dsh-demo-cli

Petit utilitaire de calculs statistiques, utilise comme **depot de demonstration** pour prouver
que les workflows `audit-correction` et `preparation-publication` de DSH s'executent reellement
et que leurs criteres de succes sont verifiables par commande.

## Contenu

- `src/dshdemo/calc.py` : `moyenne()`, `mediane()`, `clamp()`.
- `tests/test_calc.py` : tests unitaires (pytest).

## Installation

```bash
python -m pip install -e .
```

## Usage

```python
from dshdemo.calc import moyenne
print(moyenne([1, 2, 3]))  # 2.0
```

## Tests

```bash
python -m pytest -q
```

8 tests couvrent le cas nominal et les cas limites (sequence vide, un element, bornes inversees).

## Limites

- Aucune dependance externe : `moyenne` exige une sequence non vide (sinon `ValueError`).
- Pas de gestion des `NaN`/infinis : non couvert par la version 1.0.0.

## Etat de depart (volontairement imparfait)

Ce depot est cree avec quatre defauts reels, documentes dans `AUDIT.md` par le workflow
`audit-correction` : erreur de division par zero sur une liste vide, absence de test sur ce cas,
absence de CI, absence de licence. Ils sont corriges sur la branche `fix/audit-01` avec une PR.
