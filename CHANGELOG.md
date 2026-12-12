# Released versions
## [1.0.0] - 2026-12-12

### Corrige
- AC-01 : `moyenne([])` leve `ValueError` au lieu de `ZeroDivisionError`.
- AC-02 : 5 tests de cas limites ajoutes (8 au total).

### Ajoute
- AC-03 : workflow GitHub Actions (pytest 3.10/3.11/3.12 + scan de secrets).
- AC-04 : licence MIT.
- Empaquetage `pyproject.toml` verifie par `pip wheel --no-build-isolation` (dry-run local).

## [0.1.0] - 2026-12-12

### Ajoute
- `dshdemo.calc` : `moyenne`, `mediane`, `clamp`, `etendue`.
- 3 tests nominaux.
