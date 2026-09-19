# Métricas de causalidad para comparar contra el *attention* del TFT

Documento de apoyo para la Semana 3 del calendario (*"análisis del attention como predictor y
comparación con métricas de causalidad"*). Sirve para dos cosas: decidir qué implementar, y tener a mano
las referencias si Enrique pregunta de dónde sale cada propuesta.

Última actualización: 2026-09-19.

---

## 0. El encuadre, antes de elegir métrica

Hay que separar tres cosas que se confunden con facilidad:

1. **Causalidad predictiva (tipo Granger)** — "¿el pasado de X reduce el error de predecir Y, más allá
   del pasado de Y y del resto?". Es lo que miden Granger, transfer entropy y PCMCI. Es una afirmación
   sobre **información**, no sobre mecanismo.
2. **Causalidad estructural / intervencional** — "¿si movemos X, cambia Y?". Requiere intervenciones o
   supuestos fuertes. En ionosfera no la tenemos y no la vamos a reclamar.
3. **Saliencia del modelo (attention)** — "¿a qué le da peso *este* modelo?". No es ninguna de las dos
   anteriores. Los pesos de atención se pueden reordenar sin cambiar la predicción
   (Jain & Wallace 2019), así que "el modelo atiende a X" no implica ni que X cause Y ni que el modelo
   necesite X.

**Lo que sí es defendible y es lo que hacemos**: medir la **concordancia** entre (1) y (3). Si coinciden,
es un argumento de validez del modelo. Si discrepan, es un diagnóstico — y las dos lecturas posibles
(el modelo ignora información / el modelo explota algo no lineal que la métrica agregada no ve) se
distinguen con el análisis por régimen del notebook 09.

---

## 1. Implementadas ya — `inference/scripts/causality_metrics.py`

Las tres corren con lo que ya hay en `darts_env` (numpy/scipy/pandas/sklearn), en CPU, sobre datos
horarios, y todas están **condicionadas** al pasado del target y al pasado del resto de covariables.
Esto último es lo que separa una comparación seria de una ingenua: la versión bivariada le atribuye a
F10.7 el efecto de Kp simplemente porque ambos comparten el ciclo solar.

### 1.1 Granger condicional (lineal)

Test F entre el modelo completo y el modelo sin los lags de X.

- **A favor**: es *la* referencia clásica, tiene p-valor analítico, es barata y nadie la va a discutir.
- **En contra**: solo ve relaciones lineales. La respuesta de `hmF2` al forzamiento geomagnético no lo es.
- **Referencia moderna útil**: Shojaie & Fox (2022), *Granger Causality: A Review and Recent Advances*,
  *Annual Review of Statistics and Its Application*.

### 1.2 Granger predictivo no lineal (Δ R² fuera de muestra)

Mismo contraste, pero con un gradient boosting y evaluando fuera de muestra con split temporal.

- **A favor**: agnóstico al modelo, capta no linealidad, y usa exactamente el mismo criterio con el que
  evaluamos el TFT (error de predicción). Eso hace la comparación con el attention más honesta.
- **En contra**: sin p-valor analítico; hay que usar permutaciones si se quiere significancia.
- **Referencia**: es la misma idea que la *neural Granger causality* de Tank et al. (2021, *IEEE TPAMI*),
  que usa redes con penalización de grupo sobre los lags de entrada; aquí se sustituye la red por
  boosting para no tener que entrenar nada.

### 1.3 Transfer entropy condicional (copula gaussiana)

TE(X→Y | pasado de Y, pasado del resto), estimada transformando cada variable a *normal scores* y
aplicando la fórmula cerrada de información mutua condicional gaussiana. Significancia por surrogates de
bloques circulares (preservan la autocorrelación del driver).

- **A favor**: capta cualquier dependencia monótona; mucho más estable que un estimador k-NN (KSG) con
  este número de variables condicionantes; **tiene precedente directo en este dominio** — Johnson & Wing
  han usado información mutua y transfer entropy para el acoplamiento viento solar–magnetosfera–ionosfera
  (*Entropy* 2020, 2021).
- **En contra**: la copula gaussiana da una cota inferior de la MI real; no captura dependencias no
  monótonas.
- **Referencias**: Schreiber (2000) para TE; Ince et al. (2017, *Human Brain Mapping*) para el estimador
  de copula gaussiana; Johnson & Wing (2021), *Entropy* 23(4):390 para la aplicación al sistema
  solar–magnetosfera–ionosfera.

---

## 2. Propuestas para el siguiente paso, en orden de lo que yo haría

### 2.1 PCMCI+ — la que propondría primero

**Qué es**: descubrimiento causal para series temporales que combina una fase de selección de condiciones
(PC1) con un test de independencia condicional momentáneo (MCI). Está diseñado específicamente para el
caso que tenemos: series **fuertemente autocorrelacionadas**, muchas variables, y necesidad de controlar
la tasa de falsos positivos.

**Por qué encaja aquí mejor que ninguna otra**: devuelve un grafo con **enlaces por lag** y p-valor. Eso
significa que se puede comparar no solo contra el *ranking de variables* del attention, sino contra el
**perfil temporal de atención por lag** — que es una comparación mucho más fina y mucho más vendible
que la que tenemos hoy. Es literalmente la misma forma de dato en los dos lados.

**Estado del arte en nuestro dominio**: PCMCI es el estándar de facto en ciencias de la Tierra y clima
desde Runge et al. (2019); hay aplicaciones publicadas a clima espacial.

**Coste**: `pip install tigramite` en `darts_env`. CPU. Con ~6 variables y lags hasta 24 h sobre datos
horarios corre en minutos por estación. El test de independencia condicional se elige según supuestos:
`ParCorr` (lineal, rapidísimo), `GPDC` o `CMIknn` (no lineales, más caros).

**Referencias**: Runge et al. (2019), *Detecting and quantifying causal associations in large nonlinear
time series datasets*, *Science Advances* 5(11); Runge (2020) para PCMCI+ con enlaces contemporáneos;
paquete https://github.com/jakobrunge/tigramite

### 2.2 Descomposición de información parcial (única / redundante / sinérgica)

**Qué es**: descompone la información que dos fuentes (Kp y F10.7) aportan conjuntamente sobre el target
en cuatro partes: lo único de cada una, lo redundante entre ambas, y lo sinérgico (información que solo
existe cuando se miran juntas).

**Por qué es *la* pregunta interesante para nuestro caso**: responde algo que ninguna métrica de arriba
responde, y que explicaría directamente el Δ MAE ≈ 0 del notebook 08 **sin necesidad de invocar el bug
de entrenamiento**: si Kp y F10.7 son en gran medida **redundantes** entre sí y con el ciclo diurno que
el modelo ya recibe por los encoders cíclicos, entonces darle las dos no puede ayudar mucho. Eso
convertiría un resultado negativo en un resultado explicado.

**Estado del arte**: es el enfoque del trabajo más reciente que he encontrado en clima espacial —
Dai et al. (2025), *Extreme Solar Storm Reveals Causal Interactions in Space Weather*
(arXiv:2508.06507), que aplica una descomposición sinérgico-única-redundante sobre once observables
(F10.7, Dst, Kp, Bz, velocidad del viento solar, VTEC…) en 273 tormentas geomagnéticas entre 1980 y 2024.
Es reciente, es exactamente nuestro dominio, y usa variables que ya tenemos.

**Coste**: más alto. Los estimadores de PID son delicados con datos continuos. Yo lo propondría como
extensión de Semana 4 o de la fase de paper, no como algo para esta semana.

### 2.3 Convergent Cross Mapping (CCM)

**Qué es**: detecta acoplamiento en sistemas dinámicos deterministas reconstruyendo el atractor por
embedding de retrasos (Sugihara et al., *Science* 2012).

**Cuándo tendría sentido**: la ionosfera es un sistema dinámico forzado, y CCM está pensado justo para
casos donde Granger falla (sistemas deterministas débilmente acoplados). Es un buen complemento
*conceptual*.

**Por qué no lo pondría primero**: es sensible a la elección de dimensión de embedding y al ruido de
observación, y nuestros datos tienen imputación (columna `is_missing` no es decorativa). Con datos
imputados por spline, un método basado en reconstrucción de atractor es fácil de criticar.

### 2.4 Attention esparso para Granger — el puente explícito

Hay una línea de trabajo que hace exactamente lo que estamos discutiendo, pero al revés: **usar la
atención como estimador de causalidad de Granger**, en vez de compararlas. El trabajo de referencia
reciente es *Transformers with Sparse Attention for Granger Causality* (CODS-COMAD 2024,
arXiv:2411.13264), que impone esparsidad temporal sobre la atención y calcula índices de Granger
enmascarando variables.

**Para qué nos sirve**: (a) es la cita natural para justificar por qué esta comparación es una pregunta
de investigación legítima y no una ocurrencia; (b) su técnica de **enmascarar una variable y medir el
cambio en la predicción** es una tercera vía que podríamos implementar sobre nuestro TFT sin cambiar
nada del entrenamiento — sería una "importancia por ablación", que es más fiel que la atención y más
barata que reentrenar. **Si hay tiempo para una cosa más, yo haría ésta.**

**Caveat honesto**: el paper evalúa solo sobre datos sintéticos.

---

## 3. Lo que yo propondría decirle a Enrique

1. Ya tenemos tres métricas condicionadas corriendo y comparadas contra el attention (notebook 10).
2. La comparación actual es variable-a-variable. **La comparación que de verdad queremos es por lag**, y
   para eso PCMCI+ es la herramienta correcta — pedir permiso para instalar `tigramite`.
3. Hay una pregunta previa que conviene contestar antes de concluir nada sobre las exógenas: **¿Kp y
   F10.7 son redundantes entre sí?** Si lo son, el Δ MAE ≈ 0 tiene una explicación que no es el
   sub-entrenamiento.
4. Una extensión barata y más fiel que el attention: **importancia por ablación** (enmascarar una
   covariable en inferencia y medir el aumento de error). No requiere re-entrenar.
5. Recordar el encuadre: todo esto es causalidad predictiva, no mecanismo. Y el attention no es una
   explicación.

---

## Referencias

- Jain & Wallace (2019). *Attention is not Explanation*. NAACL. https://arxiv.org/abs/1902.10186
- Runge et al. (2019). *Detecting and quantifying causal associations in large nonlinear time series
  datasets*. Science Advances 5(11). https://www.science.org/doi/10.1126/sciadv.aau4996
- tigramite (PCMCI / PCMCI+). https://github.com/jakobrunge/tigramite
- Johnson & Wing (2021). *Causality and Information Transfer Between the Solar Wind and the
  Magnetosphere–Ionosphere System*. Entropy 23(4):390. https://doi.org/10.3390/e23040390
- Wing & Johnson (2020). *Measuring Information Coupling between the Solar Wind and the
  Magnetosphere–Ionosphere System*. Entropy 22(3):276. https://doi.org/10.3390/e22030276
- Dai et al. (2025). *Extreme Solar Storm Reveals Causal Interactions in Space Weather*.
  https://arxiv.org/abs/2508.06507
- *Transformers with Sparse Attention for Granger Causality* (CODS-COMAD 2024).
  https://arxiv.org/html/2411.13264v1
- Tank et al. (2021). *Neural Granger Causality*. IEEE TPAMI.
- Ince et al. (2017). *A statistical framework for neuroimaging data analysis based on mutual
  information estimated via a Gaussian copula*. Human Brain Mapping 38(3).
- Schreiber (2000). *Measuring Information Transfer*. Physical Review Letters 85(2).
- Sugihara et al. (2012). *Detecting Causality in Complex Ecosystems*. Science 338(6106).
