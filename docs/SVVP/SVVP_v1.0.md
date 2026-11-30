# Software Verification and Validation Plan (SVVP)

**Version:** 1.0 (Final Validation Report)  
**Date:** 2026-11-30  
**Project:** Household Electricity Consumption Analysis Application  

---

## 1. Test Environment

- **Operating system:** Windows 11 (64-bit, Build 10.0.26200)
- **Web server / App runner:** Streamlit Local Server 1.67.0
- **Web browser:** Google Chrome / Microsoft Edge (latest stable)
- **Backend framework & libraries:** Python 3.15.0b4, Pandas 3.1.1, NumPy 2.5.5, Matplotlib 3.11.2, Seaborn 0.13.2, Statsmodels 0.15.0, Scikit-learn 1.9.1, Pytest 9.2.0
- **Database / Storage system:** Normalized Relational CSV files (data/processed/: users.csv, households.csv, user_households.csv, appliances.csv, measurements.csv) ingested from cp1252 raw CSV (100,000 rows, 500 European smart homes)
- **Client device:** Desktop / Laptop PC (1920x1080 display resolution)

## 2. Test Scenarios (19 / 19 OK)

| Test ID | Traceability | Scenario Description | OK / KO | Evidence |
| :--- | :--- | :--- | :---: | :--- |
| **AUTH-01** | `UC-01 / FR-01` | Valid Admin login | **`OK`** | Passed in test_auth_service.py & test_ui_auth.py (500 homes visible). |
| **AUTH-02** | `UC-01 / FR-01` | Valid User login (multi-home) | **`OK`** | Passed in test_auth_service.py & test_ui_auth.py (scoped to 3 homes). |
| **AUTH-03** | `UC-01 / FR-01` | Invalid password or unknown user | **`OK`** | Passed in test_auth_service.py & test_ui_auth.py (uniform error). |
| **AUTH-04** | `UC-01 / FR-01` | Empty credentials & Logout | **`OK`** | Passed in test_auth_service.py & test_ui_auth.py (session cleared). |
| **RBAC-01** | `UC-03, UC-04 / NFR-03` | Unauthorized home access blocked | **`OK`** | Passed in test_auth_service.py & test_analytics.py (batch & single blocked). |
| **DATA-01** | `UC-02 / FR-02, NFR-02` | Valid CSV ingestion & raw fidelity | **`OK`** | Passed in test_repository.py & test_ui_admin_data.py (exact raw fidelity). |
| **DATA-02** | `UC-02 / FR-02, NFR-03` | Referential integrity & bad CSV rejected | **`OK`** | Passed in test_repository.py & test_ui_admin_data.py (orphan FK caught). |
| **VIS-01** | `UC-03 / FR-03` | Default daily consumption view | **`OK`** | Passed in test_analytics.py & live Streamlit UI verification. |
| **VIS-02** | `UC-03 / FR-03` | Granularity switch (Monthly / Yearly) | **`OK`** | Passed in test_analytics.py (totals & counts match raw rows). |
| **VIS-03** | `UC-04 / FR-04` | Compare up to 5 homes (valid boundary) | **`OK`** | Passed in test_analytics.py (distinct color map verified). |
| **VIS-04** | `UC-04 / FR-04` | Compare >5 homes (invalid boundary) | **`OK`** | Passed in test_analytics.py (comparison limit = 5 enforced). |
| **VIS-05** | `UC-05 / FR-05` | Global average benchmark overlay | **`OK`** | Passed in test_analytics.py (covers full 500-home population). |
| **VIS-06** | `UC-06 / FR-06` | Appliance filtering (Exclude Fridge & Empty) | **`OK`** | Passed in test_analytics.py (10 categories & empty guard verified). |
| **AI-01** | `UC-07 / FR-07, NFR-02` | Dual-baseline training & isolated cleaning | **`OK`** | Passed in test_prediction_service.py (OLS R2=0.757, HGB R2=0.746, disk bytes identical). |
| **AI-02** | `UC-07 / FR-07` | Valid prediction inference (both models) | **`OK`** | Passed in test_prediction_service.py (OLS & HGB both verified). |
| **AI-03** | `UC-07 / FR-07` | Invalid prediction inputs (boundary) | **`OK`** | Passed in test_prediction_service.py (6 boundary cases passed). |
| **AI-04** | `UC-07 / Extra Bonus` | Dual-model prediction curve comparison | **`OK`** | Passed in test_prediction_service.py (timeline & 51-pt sweep passed). |
| **EXP-01** | `UC-08 / FR-08 Bonus` | Monthly & Yearly summary report export | **`OK`** | Passed in test_export_service.py (exact per-resident math verified). |
| **NFR-01** | `UC-03, UC-08 / NFR-01` | Performance benchmark (500 homes) | **`OK`** | Passed in test_export_service.py (< 2.0 s; all 61 pytests in 12.25 s). |

## 3. Success Metrics

$$\text{Success Rate (\%)} = \frac{19}{19} \times 100\% = 100.0\%$$

- **Total Scenarios Executed:** 19 (18 planned + 1 Extra Bonus `AI-04`)
- **Passed (`OK`):** 19 | **Failed (`KO`):** 0
- **Automated Pytest Suite:** `61 passed in 12.25s` (0 failures, 0 warnings)

## 4. Acceptance Criteria

- [x] **Unconditional Acceptance (`100%`):** All 19 scenarios pass (`OK`), 0 critical/major defects.
- [ ] **Conditional Acceptance (`85% – 99%`)**
- [ ] **Rejection (`< 85%`)**

**Final Decision:** **UNCONDITIONAL ACCEPTANCE (100.0%)**
