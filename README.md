# Where Does Ionospheric Predictability Reside?

Multi-station forecasting of Digisonde parameters (foF2, hmF2 and h'F2) six hours ahead with Temporal Fusion Transformers, tested on stations the model never saw, and an audit of where the forecast skill comes from using four attribution methods, including the model's own attention.

Undergraduate thesis at Universidad de Ingeniería y Tecnología (UTEC), carried out with MIT Haystack Observatory. The current version of the pipeline is **v5**; earlier versions are kept in `archive/`.

## Motivation

The F2 layer controls high frequency radio propagation, adds range errors to GNSS positioning and bends radar beams. Its peak density (foF2) and peak height (hmF2) change with the hour, the season, the solar cycle and geomagnetic storms, and empirical climatologies such as IRI only capture the average behaviour. A forecast a few hours ahead that works anywhere on the globe, including where there is no long training record, is useful for operations. Knowing *which* inputs carry that skill, the parameter's own history, the station's geography or solar and geomagnetic indices, is needed to trust it and to decide what data to collect.

## Data

* **Source:** GIRO Digisonde network through DIDBase (Lowell GIRO Data Center), downloaded with `data_download/fetch_coverage.py`. Raw data are not included in this repository.
* **Stations:** 21 Digisondes kept out of 39, covering northern mid latitudes, southern mid latitudes and the magnetic equator (map: `figures/en/fig_mapa_estaciones.png`).
* **Period and resolution:** 2000 to 2025 on a 15 minute grid. Each grid instant takes the closest measurement within ±7.5 min.
* **Targets:** foF2, hmF2 and h'F2.
* **Quality control** (`inference/scripts/qc_v5.py`):
  * ARTIST confidence score of at least 50, except 55, plus manually scaled values;
  * URSI qualifying letters D and E and foF2 below 1 MHz removed;
  * heights below 105 km removed;
  * a causal 5σ filter against the same hour over the previous 15 days (Pignalberi et al., 2018).
* **Gaps:** filled causally with forward fill and marked with fill flags, so no future value leaks into the past. The loss ignores filled targets.
* **Split** (`inference/scripts/fase0_striping.py`, `inference/scripts/datos_v5.py`): global 81 day calendar blocks assigned to train, validation and test by solar activity tercile, with purge and embargo between sets. 2024 and 2025 are held out as a future test.
* **Forcings** (`Helio/`): F10.7P, sunspot number, Kp and Dst. These are small public index files and are versioned.

## Model

Darts `TFTModel` trained by `train_tft_v5.py`:

| Setting | Value |
|---|---|
| Context | 288 steps, 72 h |
| Horizon | 24 steps, 6 h; 96 steps, 24 h, for the comparison with LIFT |
| Output | quantiles 0.1, 0.5 and 0.9; pinball loss masked on filled values |
| Size | hidden 64, 2 LSTM layers, 4 attention heads, dropout 0.1 |
| Training stations | MILL, JICA and GRAH by default; any list with `--train_stations` |

Input groups:

* history of the target;
* the other ionosonde parameters;
* station and clock: coordinates, calendar and hour, in universal time or local solar time (`--hora_local`);
* forcings, only in the **Helio** variant;
* fill flags.

One model is trained per target. LightGBM and Ridge with identical inputs (`baselines_ml_v5.py`), and persistence, climatology and IRI (`baselines_v5.py`), are the references.

## Experiments

All runs go through `inference/jobs/job_v5.sh`, which trains, requeues itself until early stopping writes `checkpoints/<model>/DONE`, and then launches the evaluation.

| Experiment | Command |
|---|---|
| Base, history and station inputs only | `sbatch -J TFTv5_base_hmF2 inference/jobs/job_v5.sh base hmF2` |
| Helio, adds F10.7P, sunspot number, Kp and Dst | `sbatch -J TFTv5_helio_hmF2 inference/jobs/job_v5.sh helio hmF2` |
| Helio with local solar time | `sbatch -J TFTv5_lst_hmF2 inference/jobs/job_v5.sh helio hmF2 --hora_local` |
| 24 h horizon | `sbatch -J TFTv5_h96_hmF2 inference/jobs/job_v5.sh helio_h96 hmF2 --hora_local` |
| Seeds | append `--seed 43` or `--seed 44` |
| Wide network, 3 folds of 7 stations | three runs with `--hora_local --train_stations <the 14 other stations> --tag cvA` (and `cvB`, `cvC`), submitted with `--export=ALL,EVAL_ZS=_cv21`; then `python inference/scripts/red_amplia_v5.py --target hmF2` (also `foF2` and `hF2`) |
| Other architectures | `--arch transformer`, `tide`, `nhits`, `dlinear` or `nlinear` |

Folds of the wide network (each fold is held out by one model):

| Fold | Northern mid latitude | Southern mid latitude | Low latitude |
|---|---|---|---|
| A | MILL, NICO, JEJU | GRAH, MADI | JICA, KWAJ |
| B | PRUH, EGLI, LUAL | HERM, PORT | FORT, GUAM |
| C | CHIL, MOSC | LOUI, LEAR, CACH | ASCE, BOA_ |

Analysis scripts, all in `inference/scripts/`:

| Question | Script |
|---|---|
| Permutation Shapley by input group | `ablacion_v5.py` |
| Retraining without each group | `descomposicion_reentrenamiento_v5.py`, `baselines_ml_v5.py` |
| Conditional Granger and transfer entropy | `causality_metrics.py` |
| Attention weights and attention versus autocorrelation | `atencion_v5.py`, `atencion_vs_rezago_v5.py`, `concordancia_v5.py` |
| Artificial clock shift | `desfase_v5.py` |
| Forcings in storms and versus horizon | `contraste_horizonte_v5.py`, `intervalo_semillas_v5.py` |
| Comparison with LIFT | `lift_inspeccion_v5.py`, `lift_por_banda_v5.py`, `ic_rmse_lift_v5.py` |
| Consolidated tables | `analisis_e19_v5.py`, `bootstrap_bloques_v5.py` |

Outputs land in `inference/results_v5/`; the consolidated tables are in `inference/results_v5/tablas/`.

## Results

hmF2, 6 h horizon, test blocks, unless stated otherwise. Every number comes from `inference/results_v5/tablas/`.

| Result | Value | Table |
|---|---|---|
| MAE at the training stations | TFT 17.6 km; IRI 29.3 km; 24 h persistence 23.7 km | `lineas_base.csv` |
| Skill over IRI, foF2 and hmF2 | 34 % to 42 %, test blocks and 2024 to 2025; IRI does not model h'F2 | `lineas_base.csv` |
| LightGBM, Ridge with the same inputs | LightGBM ties the TFT; Ridge 4 % to 7 % worse | `lineas_base.csv` |
| Coverage of the 80 % interval | 72 % to 76 % | `por_horizonte.csv` |
| Unseen station, Pruhonice | 30.1 km in universal time; 15.5 km with local solar time; 14.7 km when it is in training | `lineas_base.csv` |
| Artificial 3 h clock shift, universal time | MAE +50 %; no change with local solar time | `desfase_artificial.csv` |
| Wide network, 14 training stations | all 21 stations beat IRI as unseen stations; Kwajalein from 23 % worse to 28 % better than IRI | `red_amplia_hmF2.csv` |
| 24 h versus LIFT, mean RMSE per forecast | low latitude 32.8 km, LIFT 26.5 km; mid latitude 24.1 km, LIFT 19.7 km | `lift_por_banda.csv`, `red_amplia_hmF2_H96.csv` |
| Shapley importance, training stations | geography 76.1 %, history 20.9 %, other parameters 2.5 %, forcings 0.5 % | `shapley.csv` |
| Attention weight on the forcings | 26.5 % | `results_v5/atencion/` |
| Forcings during storms, Kp of 5 or more | interval score +6 % to +16 %, median +3 % to +7 % | `pareado.csv`, `intervalo_por_forzante_semillas.csv` |
| Attention profile versus data autocorrelation | correlation 0.64 to 0.87 | `results_v5/atencion_rezago/` |
| Other architectures | Transformer, TiDE and N-HiTS within 1.3 km of the TFT | `results_v5/eval/*_LST_hmF2/` |
| Wide network, foF2 | all 21 unseen stations beat IRI; skill 31.5 % [30.6, 32.3], 39.6 % in 2024 to 2025; 23.7 % lower MAE than the 3 station model on the 18 stations it did not see | `red_amplia_foF2.csv` |
| Wide network, h'F2, against station climatology because IRI does not model h'F2 | skill 13.2 % [12.8, 13.6]; 19 of 21 stations above climatology, JEJU and PORT tie; 10.0 % lower MAE than the 3 station model on the 18 stations it did not see | `red_amplia_hF2.csv` |

Key figures, regenerated by `figures/hacer_figuras.py --lang en`:

| | |
|---|---|
| ![MAE per target](figures/en/fig_mae_estaciones.png) | ![Clock shift](figures/en/fig_desfase_artificial.png) |
| ![Wide network skill map](figures/en/fig_mapa_habilidad.png) | ![Comparison with LIFT](figures/en/fig_lift_v2.png) |
| ![Importance by method](figures/en/fig_ranking_metodos.png) | ![Attention](figures/en/fig_atencion_pesos.png) |

**Takeaway.** Six hour predictability lives in the parameter's own recent history and in knowing the local hour. Forcings help only in storms, and attention tells *when* the model looks, not *which* variable matters.

## How to run

### Installation

```bash
conda env create -f environment.yml      # exact environment used on Engaging (Python 3.11)
conda activate darts_env
cp configs/env.example .env              # optional, see the variables inside
```

`requirements.txt` lists the same packages without versions, for a plain `pip install -r requirements.txt` on Python 3.11.

Every script resolves paths from `IONO_BASE_DIR` and, when it is unset, from the repository root. Run everything from the repository root.

### Data

```bash
sbatch data_download/run_coverage.sh        # downloads DIDBase into outputs/<STATION>_data.txt (job array)
sbatch data_download/run_merge_coverage.sh
python inference/scripts/preprocess_v5.py   # QC and chunks into TFT_Chunks_v5/ and TFT_Chunks_v5_Helio/
python inference/scripts/fase0_striping.py  # 81 day block assignment
```

### Training on a local GPU

```bash
python train_tft_v5.py --target hmF2 --variant helio --hora_local --smoke   # short timing run
python train_tft_v5.py --target hmF2 --variant helio --hora_local
```

### Training on SLURM

```bash
sbatch -J TFTv5_lst_hmF2 inference/jobs/job_v5.sh helio hmF2 --hora_local
```

`job_v5.sh` is written for the MIT Engaging cluster: partitions, the `l40s` GPU request and the `--mail-user` line should be adapted to your account. It also:

* checks that the GPU is free and resubmits itself on another node if not;
* trains for about 5.2 h of the 6 h limit;
* requeues itself until early stopping, after 3 epochs without a better validation loss, writes `DONE`;
* launches `job_v5_eval.sh` automatically.

Optional environment variables, passed with `--export=ALL,...`:

* `PART_LIST=mit_normal_gpu,mit_preemptable` adds partitions and `--requeue`;
* `EXCLUDE_NODES` lists nodes to avoid;
* `ANALISIS=1` also runs the attribution analyses after evaluation;
* `SMOKE=1` runs a short test.

### Resuming from a checkpoint

Resuming is automatic. `train_tft_v5.py` reloads the last checkpoint in `checkpoints/<model>/`, appends each epoch to `checkpoints/<model>/resume_log.csv`, and `ckpt_utils.py` picks the checkpoint with the best real validation loss for evaluation. To resume by hand, run the same command again with the same arguments, which give the same model name. Do not run two jobs of the same model at the same time; they write to the same folder.

### Evaluation and figures

```bash
python inference/scripts/predict_v5.py --target hmF2 --variant helio --name TFT_v5_Helio_LST_hmF2 [--zero_shot_all]
python inference/scripts/analisis_e19_v5.py
cd figures && python hacer_figuras.py --lang en
```

## Repository structure

```
forecast-ionosonde/
├── README.md
├── environment.yml              exact conda environment (darts_env)
├── requirements.txt
├── configs/env.example          environment variables
├── train_tft_v5.py              training (current version)
├── data_download/               DIDBase download: fetch_coverage.py, run_coverage.sh, run_merge_coverage.sh
├── Helio/                       forcing indices: F10.7P, sunspot number, Kp, Dst
├── inference/
│   ├── scripts/                 v5 pipeline: preprocessing, QC, split, prediction, baselines, analyses
│   ├── jobs/                    SLURM jobs: job_v5*.sh, variants.sh, vigia_cv_v5.sh
│   ├── results_v5/              outputs; consolidated tables in tablas/
│   ├── results_v4/fase0/        block assignment used by v5 (asignacion_B81.csv)
│   └── results/                 causality outputs
├── figures/                     figure code and extracted data; English figures in en/
├── docs/                        data notes, causality metrics, runbooks, presentations/
└── archive/
    ├── v1_v4/                   training scripts v1 to v4, old jobs and analysis scripts
    ├── notebooks/               exploratory notebooks from v1 to v4, as run on the cluster
    └── tec/                     TEC experiments, not part of the thesis
```

## History

Versions v1 to v3 used a 21 day context window (2016 steps) with the same 6 h horizon and quantiles, trained on MILL, JICA and GRAH and evaluated zero-shot on PRUH and EGLI; the Helio experiment then added Kp and F10.7 as past covariates (`archive/v1_v4/training/train_tft_v2.py`). That is the version presented at CEDAR 2026. v4 fixed checkpoint resumption and scaling. v5 rebuilt the preprocessing without leakage, added quality control, the block split and local solar time, shortened the context to 72 h, and extended the evaluation to the 21 station network. Only v5 results are citable.

## Citation and presentations

* García Hurtado, A., Samanes, J., López, C., and Rojas Villalba, E. (2026). *Predictive Observability of the Equatorial Ionosphere Using GNSS and Ionosonde Data*. AGU Annual Meeting 2026, San Francisco, poster SA23C-3261. The poster, presented as *Where Does Ionospheric Predictability Reside? Multi-station Digisonde Forecasting with Temporal Fusion Transformers*, is in `docs/presentations/`.
* García Hurtado, A., et al. (2026). [TODO: CEDAR 2026 poster title, session and poster number]. CEDAR Workshop 2026.
* García Hurtado, A. (2026). *¿Dónde reside la predictibilidad ionosférica? Pronóstico multiestación de parámetros de ionosonda con TFT y evaluación de la atención como explicación*. Undergraduate thesis, Universidad de Ingeniería y Tecnología, Lima. Advisors: E. Rojas and C. López.
* Paper: in preparation.

```bibtex
@misc{garciahurtado2026agu,
  author       = {Garc{\'i}a Hurtado, Alvaro and Samanes, Jorge and L{\'o}pez, Cristian and Rojas Villalba, Enrique},
  title        = {Predictive Observability of the Equatorial Ionosphere Using GNSS and Ionosonde Data},
  howpublished = {AGU Annual Meeting 2026, poster SA23C-3261},
  year         = {2026}
}
```

## Acknowledgments

This work was carried out at MIT Haystack Observatory and Universidad de Ingeniería y Tecnología (UTEC), under the supervision of Enrique Rojas (MIT Haystack) and Cristian López (UTEC). Training ran on the MIT Engaging cluster. We thank the GIRO network and the Lowell GIRO Data Center for the Digisonde data through DIDBase, and GFZ Potsdam and NASA OMNIWeb for the geomagnetic and solar indices.
