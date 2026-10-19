# Definicion de variantes de modelo v4. Se usa con:  source inference/jobs/variants.sh; set_variant VARIANT TARGET
# Cada par (base/helio, tecset_base/tecset_tec, tec_uni/tec_iono) se compara en los notebooks
# como BASE (sin la informacion extra) frente a HELIO (con ella), en su propia carpeta de resultados.
set_variant () {
    VARIANT=$1; TARGET=$2
    [ "$TARGET" = "foF2" ] && NOSC="" || NOSC="--no_scalef2"
    case $VARIANT in
      base)        MODEL_NAME="TFT_Exp_21_Dias_Base_v4_${TARGET}";       ARGS="$NOSC";                                                 SLOT=base;  RESULTS=results_v4;     PAIR=helio ;;
      helio)       MODEL_NAME="TFT_Exp_21_Dias_Helio_v4_${TARGET}";      ARGS="$NOSC --use_helio_params";                              SLOT=helio; RESULTS=results_v4;     PAIR=base ;;
      tecset_base) MODEL_NAME="TFT_Exp_21_Dias_TECset_Base_v4_${TARGET}"; ARGS="$NOSC --data_dir TFT_Chunks_TEC";                       SLOT=base;  RESULTS=results_tec_iono; PAIR=tecset_tec ;;
      tecset_tec)  MODEL_NAME="TFT_Exp_21_Dias_TECset_TEC_v4_${TARGET}";  ARGS="$NOSC --data_dir TFT_Chunks_TEC --extra_covs TEC tec_missing"; SLOT=helio; RESULTS=results_tec_iono; PAIR=tecset_base ;;
      tec_uni)     MODEL_NAME="TFT_Exp_21_Dias_TEC_Uni_v4";               ARGS="--data_dir TFT_Chunks_TEC --covs tec_missing";          SLOT=base;  RESULTS=results_tec;    PAIR=tec_iono ;;
      tec_iono)    MODEL_NAME="TFT_Exp_21_Dias_TEC_Iono_v4";              ARGS="--data_dir TFT_Chunks_TEC --covs foF2 hF2 hmF2 yF2 is_missing tec_missing"; SLOT=helio; RESULTS=results_tec; PAIR=tec_uni ;;
      *) echo "variante desconocida: $VARIANT"; return 1 ;;
    esac
    case $VARIANT in tec_uni|tec_iono) TARGET=TEC ;; esac
}

# Si la GPU asignada no responde (p.ej. "CUDA unknown error" en un nodo defectuoso, como node3006),
# reencola el mismo job excluyendo ese nodo y sale. EXCLUDE_NODES se hereda en los reencolados.
# Uso: check_gpu <script del job> <argumentos del job>
check_gpu () {
    local script=$1; shift
    if python -c "import torch; torch.zeros(1).cuda()" >/dev/null 2>&1; then return 0; fi
    export EXCLUDE_NODES=${EXCLUDE_NODES:+$EXCLUDE_NODES,}$SLURMD_NODENAME
    local n=$(echo "$EXCLUDE_NODES" | tr ',' '\n' | sort -u | wc -l)
    echo "!!! GPU no disponible en $SLURMD_NODENAME (nodos excluidos: $EXCLUDE_NODES)"
    if [ "$n" -gt 3 ]; then echo "!!! Mas de 3 nodos con la GPU caida: no se reencola, revisar el entorno."; exit 1; fi
    sbatch -J "$SLURM_JOB_NAME" --exclude="$EXCLUDE_NODES" "$script" "$@"
    exit 0
}
