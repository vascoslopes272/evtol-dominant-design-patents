# O que enviar para o paper (Overleaf)

Dataset: 619 designs (os 2 designs sem arquitetura codificada ficam fora da análise). Branch `designs-619`. PDF de referência: P1 de 2 dez 2026, páginas do PDF.

## 1. Figuras a carregar (todas desta pasta, versão PDF)

| Figura no artigo | Ficheiro | O que mudou |
|---|---|---|
| Fig. 4 | `fig4_architecture_shares.pdf` | n = 211 em 2016–19; eixo "period" |
| Fig. 5a | `fig5a_balance_architecture.pdf` | eixo "period"; nome do ficheiro |
| Fig. 5b | `fig5b_balance_architecture_wings_number_tilt.pdf` | eixo "period"; nome do ficheiro |
| Fig. 5c | `fig5c_balance_architecture_propulsor_number.pdf` | eixo "period"; nome do ficheiro |
| Fig. 5a–c juntas | `fig5abc_balance_three_levels.pdf` | títulos dos painéis: architecture / architecture, wings number and tilt / architecture, propulsor number |
| Fig. 5d | `fig5d_disparity.pdf` | eixos "period" |
| Fig. 6a, 6b, 6c | `fig6a_modal_SLC.pdf`, `fig6b_modal_TP.pdf`, `fig6c_modal_CVT.pdf` | eixo "period" |
| Legendas Fig. 6 | `fig6_legend_SLC.pdf`, `fig6_legend_TP.pdf`, `fig6_legend_CVT.pdf` | iguais |
| Fig. 7a | `fig7a_fixed_wing_distributed_propulsion_share.pdf` | eixo "fixed-wing distributed-propulsion family" |
| Fig. 7b | `fig7b_fixed_wing_distributed_propulsion_balance.pdf` | eixo "period"; nome do ficheiro |
| Antiga Fig. 8, agora no suplemento | `supplementary/figS_exploratory_check_dQ_inside_fixed_wing_distributed_propulsion_family.pdf` | passa para o suplemento; eixo com o novo nome |

Os valores dos testes (balance, disparity, família) não mudaram. Substitui os PDF antigos e atualiza os `\includegraphics` das Figs. 5b, 5c, 7a, 7b e da figura suplementar, que têm nomes novos.

## 2. Texto do artigo (páginas do PDF)

| Pág. | Atual | Passa a |
|---|---|---|
| 1 | Tested on 621 eVTOL aircraft designs | 619 |
| 2 | A dataset of 621 eVTOL designs | 619 |
| 3 | 621 aircraft designs ... drawings of 876 patents | 619 designs, 874 patents |
| 8 | This gave 621 designs from 876 representative patents | 619 designs from 874 representative patents; acrescentar: "Two further designs, whose architecture could not be coded, were characterised but are not analysed." |
| 10 | roughly 60 designs per period to 213 (Fig. 4) | 211 |
| 13 | n 213 no eixo da Fig. 4 | vem na figura nova (211) |
| 18 | from 18 % of the designs of 2016–2019 to 39 % | 17 % to 39 % (36 de 211 = 17,1 %) |

Macros do Overleaf: `\Ndesigns` de 621 para 619 em `P1_main.tex` e `Supplementary_Material_Main.tex` (no zip de 27 nov; confirma no teu projeto atual).

## 3. Suplemento (confirmar, não está no PDF)

- Tabelas S10 e S11: 2016–19 com 211.
- Qualquer n = 213, 621 ou 876.
- Teste regional "any tilting unit", sem Bell / Textron, todos os anos: p de 0,027 para 0,029 (Holm de 0,486 para 0,529), se o suplemento os citar.
- Quota de Tilt Propulsor em 2016–19: 51 de 211 (24,2 %), sem Bell / Textron 34 de 178 (19,1 %), se citada.

## 4. O que NÃO muda

67 % e 60 % da América do Norte (159 de 238; 108 de 179); quotas da família F (2022: 47,9 % e 42,9 % protegidos; 2023: 39,6 % e 43,2 %); 198 empresas e 130 com um design; novos operadores 14, 19, 58, 81; 60 % e 75 % das três maiores arquiteturas; 3.3-fold contra 2.1-fold; 26 %, 16 %, 10 %; todos os p de Holm, balance e disparity.

## 5. Ainda em aberto

Rerun do 71 (limpa o "designs 621" nas tabelas de `07_results` do dataset; não altera nenhum número do artigo).

## Section 4.4, after the label-reliability rerun on the 619 designs

Values from 120 replicas with 10 000 permutations (`results/31_label_reliability/d619_r15_p10000`).

| Page | Now | Change to |
|---|---|---|
| 18 | "Δ𝑄 falls below its chance band in 14 to 23 % of the copies" | 13 to 26 % |
| 18 | "shows all three conditions on the protected designs in only 0.8 % of them" | "in none of them" (0 of 120; 0 of 1 000 in the check run) |

Unchanged: no level shows the three conditions together in any copy; no configuration of A, A·W·T or A·U holds more than half; 49 % and 57 % in 2020 and 2021.

Supplementary S5: refill its coding-error values from the two new `summary.csv` files (120 × 10 000 and `d619_r15_p1000_n1000`).

## Supplementary, after the rerun on the 619 designs

Source: `results/2_analysis/pending_numbers/pending_csv/`.

| Where (CSV) | Before | Now |
|---|---|---|
| Table S1, answering designs (D13a) | number of wings 542; tail type 594; fuselage motion 596; wing configuration 537; landing gear 596; symmetry 621; fuselage shape 597; booms 621 | 540; 593; 595; 536; 595; 619; 596; 619 |
| Table S1, most common fuselage shape share (D13a) | 0.64 | 0.65 |
| Table S1, answer rate of Wing Architecture and Empennage Type (D13b) | 0.86; 0.95 | 0.87; 0.96 |
| Asia-Pacific share 2016-19 (D11a) | 38 of 213 | 36 of 211 |
| Level step of 2016, patents (D12a) | 3.30 | 3.29 (still "3.3-fold") |
| Jump at the 2016 turning point (D12b) | 3.45 | 3.43 |
| Share of patent families that carry an approved aircraft (D2_17) | 32.95 % | 32.82 % |
| Two regional Spearman rows, S3.4 (D20) | n 130, rho ∓0.044, p 0.62 | n 129, rho ∓0.051, p 0.56 |
| Coding error, 15 %, 10 000 permutations (A1 to A4) | earlier run | take the new values from the CSVs |

Unchanged: weight sensitivity, family F tables and trends inside F, rarefaction 30/40/50, share window, entrants.

## Coding-error rates 5, 10, 15 and 20 %

Runs: 5 % `allowed_r05_p10000`; 10 % `d619_r10_p1000`; 15 % `d619_r15_p10000`; 20 % `d619_r20_p1000` (10 % and 20 % at 10 000 permutations still running). At every rate no level of A, A·W·T or A·U meets the share condition or all three conditions in any copy.

Section 4.4, last paragraph: it lists "runs of the coding simulation at lower rates" as future work. Remove that if 5 % and 10 % are reported.
