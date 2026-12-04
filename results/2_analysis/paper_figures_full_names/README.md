# Paper P1 figures, names written out in full

Made by `2_analysis/scripts/33_paper_figures.py` (branch `paper-figure-labels`). Same data, bands and layout as `../paper_figures/`; only the text and file names changed.

- "cohort" is now "period" on every axis and legend.
- Level codes are written out: A = architecture; A·W·T = architecture, wings number and tilt; A·U = architecture, propulsor number. The three-panel figure carries these as panel titles; the single panels carry them in the file name.
- "family F" is now "fixed-wing family with distributed propulsors" (axis of Fig 7a, axis of the supplementary figure, file names).
- Old Fig 8 (`fig7c_exploratory_check_dQ_inside_F`) is now `supplementary/figS_exploratory_check_dQ_inside_fixed_wing_family_with_distributed_propulsors`.

| old file | new file |
|---|---|
| fig5a_balance_L1 | fig5a_balance_architecture |
| fig5b_balance_L2 | fig5b_balance_architecture_wings_number_tilt |
| fig5c_balance_L3 | fig5c_balance_architecture_propulsor_number |
| fig7a_F_share | fig7a_fixed_wing_family_with_distributed_propulsors_share |
| fig7b_F_balance | fig7b_fixed_wing_family_with_distributed_propulsors_balance |
| fig7c_exploratory_check_dQ_inside_F | supplementary/figS_exploratory_check_dQ_inside_fixed_wing_family_with_distributed_propulsors |

Not changed: Fig 4 and Fig 6 (architecture names as before), CSV column names (still "cohort" inside the CSVs).
