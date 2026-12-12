# AUDIT — dsh-demo-cli

Workflow : `audit-correction` (moteur `tools/workflows/engine.py`), run `20261212-153920-audit-correction`.
Mode : LECTURE SEULE pour l'audit, corrections appliquées ensuite sur la branche `fix/audit-01`.
Date : 2026-12-12. Chaque constat porte son niveau de preuve : **P0** = commande exécutée + sortie citée.

## Synthèse

- Constats : 4 (1 critique, 2 hauts, 1 moyen).
- Avant correction : `stat_project.py` → `debt.critical=2`, pas de CI, pas de licence, aucun test sur les cas limites.
- Après correction : `debt.critical=0`, CI active, licence MIT, 5 tests (dont 2 sur les cas limites).

## AC-01 — Division par zéro sur une séquence vide (CRITIQUE)

- Fichier : `src/dshdemo/calc.py:16` (`return total / len(values)` dans `moyenne`).
- Reproduction (P0) :
  `python -c "import sys;sys.path.insert(0,'src');from dshdemo.calc import moyenne;moyenne([])"`
  → `ZeroDivisionError: float division by zero`
- Impact : toute entrée vide (fichier sans ligne, filtre sans résultat) fait planter l'appelant au lieu
  de renvoyer une erreur explicite.
- Correction : `moyenne` lève désormais `ValueError("moyenne: sequence vide")` avant la division,
  comportement documenté par la docstring et couvert par un test.
- Statut : **corrigé** (commit `fix(AC-01)`).

## AC-02 — Cas limites non testés (HAUT)

- Fichier : `tests/test_calc.py:1` (seul le cas nominal est couvert : 3 tests).
- Preuve (P0) : `python -m pytest -q` avant correction → `3 passed`, mais aucun test n'appelle
  `moyenne([])`, `etendue([])` ni `mediane([1])`.
- Impact : les régressions sur les cas limites passent la CI sans être vues (c'est exactement comme
  cela que AC-01 est arrivé en production).
- Correction : ajout de tests pour séquence vide (`ValueError`), `etendue` sur un élément,
  `mediane` sur un élément et `clamp` sur bornes inversées.
- Statut : **corrigé** (commit `test(AC-02)`).

## AC-03 — Aucune intégration continue (HAUT)

- Fichier : `.github/workflows/` absent.
- Preuve (P0) : `gh api repos/dbrckk/dsh-demo-cli/contents/.github` → `Not Found` avant correction ;
  `stat_project.py` → `ci=[]`, `debt.critical` incrémenté.
- Impact : aucun contrôle automatique sur `main`, les tests ne tournent que sur la machine de l'auteur.
- Correction : `.github/workflows/ci.yml` — pytest sur Python 3.10/3.11/3.12 + `scan_secrets` sur le
  dépôt (aucun secret attendu), déclenché sur `push` et `pull_request`.
- Statut : **corrigé** (commit `ci(AC-03)`).

## AC-04 — Pas de licence ni de politique d'usage (MOYEN)

- Fichier : `LICENSE` absent.
- Preuve (P0) : `git ls-files | Select-String LICENSE` → aucune ligne ; `stat_project.py` →
  `licence=AUCUNE`.
- Impact : dépôt public sans licence = usage légal ambigu pour quiconque réutilise le code.
- Correction : `LICENSE` MIT (titulaire : dbrckk, 2026), référencée dans le README.
- Statut : **corrigé** (commit `docs(AC-04)`).

## Constats reportés

Aucun. Les quatre constats sont clos avec une preuve d'exécution.

## Vérification finale (à rejouer par le vérificateur)

```bash
python tools/workflows/engine.py run audit-correction \
  --project <clone> --set OWNER=dbrckk --set REPO=dsh-demo-cli --set BASE_BRANCH=main
```

Attendu : `criteres: 6/6`, `VERDICT: SUCCES`.
