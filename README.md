# HLTH-20059: Pure Lean 4 Formal Resolution of HLTH-20059: Grand Challenges for Medical Physics Quality Assurance in Radiation Oncology

[![Verify Lean 4](https://github.com/sntntHb/hlth-20059-medical-physics-radiation-oncology-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20059-medical-physics-radiation-oncology-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25540506.svg)](https://doi.org/10.5281/zenodo.25540506)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20059** (Claudio Fiorino, Robert Jeraj, Catharine H. Clark, Cinzia Garibaldi, Dietmar Georg, Lena Muren, Wouter van Elmpt, et al., *"Grand challenges for medical physics in radiation oncology"*, *Radiotherapy and Oncology*, 2020, 153:7–14, `doi:10.1016/j.radonc.2020.10.001`).

## Verification
```bash
lean -o MedicalPhysicsRadiationOncologyResolution.olean MedicalPhysicsRadiationOncologyResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25540506`](https://doi.org/10.5281/zenodo.25540506)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25540505`](https://doi.org/10.5281/zenodo.25540505)
