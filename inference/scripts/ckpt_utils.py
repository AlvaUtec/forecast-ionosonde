"""Seleccion de checkpoint por MEJOR val_loss real (modo --ckpt bestval).

Por que existe: en los modelos v3 el val_loss toca fondo en las epocas 1-3 y
luego sube, asi que 'last' (epoca 10) es un modelo sobreajustado. Y el
'best-epoch=*.ckpt' de Lightning no es fiable entre corridas reanudadas.

Como elige: lee checkpoints/{MODEL}/resume_log.csv (global_step -> val_loss de
cada corrida), abre cada .ckpt del directorio para leer su global_step, y
devuelve el archivo cuyo global_step tiene el val_loss mas bajo. No depende
del numero de epoca del nombre del archivo.
"""
import os, glob, csv


def resolve_bestval_ckpt(ckpt_dir):
    import torch
    log_path = os.path.join(os.path.dirname(ckpt_dir.rstrip("/")), "resume_log.csv")
    if not os.path.exists(log_path):
        raise FileNotFoundError(f"--ckpt bestval necesita {log_path}")
    step2val = {}
    with open(log_path) as f:
        for row in csv.DictReader(f):
            try:
                step2val[int(row["global_step"])] = float(row["val_loss"])
            except (ValueError, KeyError):
                continue
    cands = []
    for path in sorted(glob.glob(os.path.join(ckpt_dir, "*.ckpt"))):
        try:
            ck = torch.load(path, map_location="cpu", weights_only=False)
            step = int(ck["global_step"])
        except Exception as e:
            print(f"    [bestval] no se pudo leer {os.path.basename(path)}: {e}", flush=True)
            continue
        val = step2val.get(step)
        print(f"    [bestval] {os.path.basename(path):45s} step={step:>6d} "
              f"val_loss={'?' if val is None else f'{val:.6f}'}", flush=True)
        if val is not None:
            # a igualdad de val_loss, preferir el archivo 'last-epoch'
            cands.append((val, not os.path.basename(path).startswith("last-epoch"), path))
    if not cands:
        raise RuntimeError(f"Ningun .ckpt de {ckpt_dir} coincide con resume_log.csv")
    val, _, path = min(cands)
    best_logged = min(step2val.values())
    if val > best_logged + 1e-9:
        print(f"    [bestval] AVISO: el mejor val_loss del log ({best_logged:.6f}) ya no "
              f"tiene archivo; se usa el mejor disponible ({val:.6f}).", flush=True)
    print(f"[+] bestval -> {os.path.basename(path)} (val_loss={val:.6f})", flush=True)
    return os.path.basename(path)


def load_training_scalers(work_dir, model_name):
    """Carga los scalers con los que se ENTRENO el modelo (checkpoints/{MODEL}/scalers.pkl).
    Con los modelos v4 (Scaler(global_fit=True)) es la unica forma correcta de escalar
    en inferencia: un unico min-max por variable, el mismo que vio el modelo."""
    import pickle
    path = os.path.join(work_dir, model_name, "scalers.pkl")
    if not os.path.exists(path):
        raise FileNotFoundError(f"--scalers ckpt necesita {path}")
    with open(path, "rb") as f:
        scaler_t, scaler_p = pickle.load(f)
    gt, gp = getattr(scaler_t, "_global_fit", None), getattr(scaler_p, "_global_fit", None)
    print(f"[+] scalers de entrenamiento cargados de {path} (global_fit: target={gt}, past={gp})", flush=True)
    return scaler_t, scaler_p


def median_series(pred, target_col):
    """pred obtenido con predict_likelihood_parameters=True (componentes q0.10, q0.50, q0.90)
    -> serie univariada con la mediana, con el nombre del target, lista para inverse_transform."""
    import numpy as np
    from darts import TimeSeries
    v = pred.values(copy=True).reshape(len(pred), -1)
    med = v[:, v.shape[1] // 2] if v.shape[1] > 1 else v[:, 0]
    return TimeSeries.from_times_and_values(pred.time_index, med.astype(np.float32), columns=[target_col])


def predict_quantiles(model, scaler_t, target_col, series_list, covs_list, n):
    """Predice un LOTE de ventanas con predict_likelihood_parameters=True y devuelve, por ventana,
    (time_index, [q0.10, q0.50, q0.90]) ya en unidades fisicas (inverse_transform de cada cuantil por separado).
    Con un min-max global el inverse es monotono, asi que el orden de los cuantiles se conserva."""
    import numpy as np
    from darts import TimeSeries
    preds = model.predict(n=n, series=series_list, past_covariates=covs_list, num_samples=1,
                          predict_likelihood_parameters=True, verbose=False)
    if not isinstance(preds, list):
        preds = [preds]
    out = []
    for pr in preds:
        v = pr.values(copy=True).reshape(len(pr), -1)
        cols = [0, v.shape[1] // 2, v.shape[1] - 1]
        qs = []
        for j in cols:
            ts = TimeSeries.from_times_and_values(pr.time_index, v[:, j].astype(np.float32), columns=[target_col])
            qs.append(scaler_t.inverse_transform(ts).values().ravel().astype(np.float64))
        out.append((pr.time_index, qs))
    return out
