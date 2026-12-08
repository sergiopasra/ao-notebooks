# Tema 4

**4.1** Un telescopio reflector de apertura $D = 1.5\text{ m}$ (con una ocultación central debida al espejo secundario de diámetro $d_{\text{sec}} = 0.45\text{ m}$) lleva acoplado un detector CCD de $16\text{ bits}$ ($0$–$65535\text{ ADU}$). Sus parámetros son: nivel de pedestal (*bias*) $b = 1200\text{ ADU}$, ganancia $g = 1.8\text{ e}^-/\text{ADU}$, capacidad de pozo (*full well*) $W = 90\,000\text{ e}^-$ y eficiencia cuántica $\text{QE} = 80\%$ en la banda $V$ ($\lambda = 550\text{ nm}$).

1. ¿Qué limita antes el rango útil de un píxel, la capacidad de pozo o la saturación del conversor ADC de 16 bits? Calcula el número máximo de cuentas netas (sin pedestal) registrables.
2. Se observa una estrella cuyo flujo incidente sobre el telescopio es $\Phi = 1.2 \times 10^4\text{ fotones}\cdot\text{s}^{-1}\cdot\text{m}^{-2}$ en la banda $V$, y cuyo perfil PSF concentra un $18\%$ de la luz total en el píxel central. Calcula la tasa de electrones generados en el píxel central y el **tiempo máximo de exposición** antes de saturar (sin producir *blooming*).
3. Si se desea observar una estrella $2.5\text{ mag}$ más brillante sin saturar, ¿cuál sería el nuevo tiempo máximo de exposición y qué estrategia observacional debería adoptarse?

**4.2** Se compara un mismo chip CCD funcionando con dos sistemas de refrigeración distintos:
* **Criostato de nitrógeno líquido** ($T \simeq 77\text{ K}$): corriente de oscuridad $i_d = 0.5\text{ e}^-/\text{píxel}/\text{h}$.
* **Célula Peltier** ($T \simeq 220\text{ K}$): corriente de oscuridad $i_d = 2.0\text{ e}^-/\text{píxel}/\text{s}$.

El detector tiene ganancia $g = 1.5\text{ e}^-/\text{ADU}$ y ruido de lectura $\sigma_R = 6\text{ e}^-$. Se observa una señal astronómica muy débil de $n_{\text{obj}} = 0.25\text{ e}^-/\text{píxel}/\text{s}$ con fondo de cielo despreciable (por ejemplo, en un filtro estrecho).

1. Calcula la relación señal/ruido ($\text{SNR}$) en un píxel para exposiciones de $t = 10\text{ s}$ y $t = 900\text{ s}$ en ambos sistemas de refrigeración, incluyendo la contribución estadística de la corriente de oscuridad.
2. En el caso del criostato (donde $i_d$ es despreciable), calcula el tiempo de exposición $t_{\text{eq}}$ a partir del cual el ruido fotónico de la señal iguala al ruido de lectura $\sigma_R$.
3. ¿En qué régimen ($\text{SNR} \propto t$ o $\text{SNR} \propto \sqrt{t}$) se encuentra cada una de las exposiciones del apartado 1 en el caso refrigerado con nitrógeno líquido?

**Nota:** Las cantidades están dadas en electrones, que siguen directamente la estadística de Poisson, no en cuentas (ADU).

**4.3** Se dispone de un detector CCD de 2048 × 2048 píxeles de 15 μm. 

Determinar el campo registrado con un telescopio de focal F = 6 m y el número de exposiciones necesarias para cubrir un campo de 100×100 arcmin² mediante un mosaico de imágenes. 

Si con este detector acoplado a un telescopio se obtienen un total de 2000 cuentas al observar una estrella durante 1000 segundos, ¿cuántas cuentas se obtendrían al observar una estrella 1 magnitud más débil y con un telescopio del doble de diámetro durante el mismo tiempo?

**4.4** Calcular la relación señal/ruido (S/N) de observaciones fotométricas realizadas con un detector CCD tras obtener el flujo en una apertura de 50 pix$^2$. La señal total de la estrella en la apertura es de 30000 ADU (1 ADU = 5 e- para este CCD), el nivel de fondo de cielo es de 1000 ADU por pixel y el ruido de lectura es de 5 ADU.

Considerar ya sustraído el nivel de pedestal y que la determinación del cielo tiene un error despreciable.

**4.5** El flujo neto medido para una estrella es de 40 cuentas/s con un cierto telescopio e instrumento CCD, empleando un filtro estrecho Δλ = 1 nm. Determinar la relación señal-ruido (S/N) para una observación de una estrella 2 magnitudes más débil que se observe con un telescopio del doble de diámetro y el mismo instrumento durante un tiempo de exposición de 90 s y con un filtro centrado en la misma longitud de onda pero con Δλ = 2 nm. 

Suponer que el espectro del objeto es aproximadamente plano dentro de los filtros.

Suponer además, que la ganancia g=1, que el nivel de pedestal ha sido sustraído y que el ruido de lectura y la contribución del cielo son despreciables.


**4.6** En un telescopio de distancia focal $F = 8.0\text{ m}$ se acopla una cámara CCD con píxeles cuadrados de $15\text{ }\mu\text{m}$, ganancia $g = 2.0\text{ e}^-/\text{ADU}$ y ruido de lectura $\sigma_R = 8\text{ e}^-$. Se realiza fotometría de apertura de una estrella débil con una apertura circular de radio $r_{\text{ap}} = 2 \times \text{FWHM}_{\text{seeing}}$.

1. Calcula la escala de placa $P$ (en $\text{arcsec/mm}$ y en $\text{arcsec/píxel}$). ¿Cuántos píxeles $A$ contiene la apertura en una noche de buen *seeing* ($\text{FWHM} = 0.8''$) y en otra de mal *seeing* ($\text{FWHM} = 1.6''$)?
2. En una exposición de $t = 300\text{ s}$ bajo cielo oscuro, el flujo neto total de la estrella dentro de la apertura es $N_O = 4000\text{ ADU}$ y el nivel de cielo es $n_C = 120\text{ ADU/píxel}$. Calcula la $\text{SNR}(O)$ en ambas condiciones de *seeing* (asumiendo estimación precisa del cielo, $M_C \gg 1$). ¿Qué ocurre con $\text{SNR}(O)$ en la noche de mal *seeing* si hay Luna llena y el fondo de cielo sube a $n_C = 1200\text{ ADU/píxel}$?
3. Si en la noche de mal *seeing* ($1.6''$, cielo oscuro) se aplica un *binning* $2\times 2$ en la lectura del CCD, ¿cuántos píxeles efectivos tiene ahora la apertura, sigue bien muestreada la PSF y cómo cambia la $\text{SNR}(O)$?

**4.7** Un instrumento de gran campo utiliza un mosaico de $2 \times 2$ CCDs de $2048 \times 2048$ píxeles de $12\text{ }\mu\text{m}$ cada uno (despreciando los huecos entre chips), acoplado a un telescopio de distancia focal $F = 4.5\text{ m}$.

1. Calcula la escala de placa y el campo de visión total del mosaico (en $\text{arcmin} \times \text{arcmin}$ y en $\text{deg}^2$).
2. En una exposición científica de $t = 600\text{ s}$ se registran los siguientes valores en dos píxeles libres de estrellas:
   * Píxel central $(x_1, y_1)$: $I_{\text{raw},1} = 3450\text{ ADU}$, pedestal $B_1 = 1000\text{ ADU}$, corriente oscura $D_1 = 15\text{ ADU}$, *flat-field* normalizado $FF_1 = 1.02$.
   * Píxel en el borde $(x_2, y_2)$ (afectado por viñeteo): $I_{\text{raw},2} = 2820\text{ ADU}$, $B_2 = 1005\text{ ADU}$, $D_2 = 18\text{ ADU}$, $FF_2 = 0.78$.

Aplica la ecuación estándar de calibración $I_{\text{cal}} = \frac{I_{\text{raw}} - B - D}{FF}$ para recuperar la señal real del fondo de cielo en ambos píxeles y comenta el resultado.

**4.8** 1. Calcula la energía (en $\text{eV}$) de un fotón en la banda infrarroja $K$ ($\lambda = 2.2\text{ }\mu\text{m}$) y compárala con la banda prohibida (*bandgap*) del silicio ($E_g \simeq 1.12\text{ eV}$).
2. En banda $K$ desde tierra, el brillo del cielo obliga a limitar cada exposición individual (*co-add*) a $t_{\text{coadd}} = 2.0\text{ s}$ para evitar la saturación. Si se requiere un tiempo total de integración de $t_{\text{tot}} = 10\text{ min}$, ¿cuántos *co-adds* hay que combinar? Si el detector tiene un ruido de lectura $\sigma_R = 18\text{ e}^-$ en modo *Correlated Double Sampling* (*CDS*), ¿cuál será el ruido de lectura efectivo al emplear muestreo *Fowler-16* ($N = 16$ lecturas al inicio y al final de cada exposición)?
3. En el infrarrojo medio ($\lambda = 10\text{ }\mu\text{m}$, por ejemplo con CanariCam en GTC), se observa una fuente puntual mediante *chopping* y *nodding*. En una secuencia se miden las cuentas totales en la apertura de la fuente (en $\text{ADU}$):
   * $\text{NodAChop1} = 120\,450$, $\quad \text{NodAChop2} = 120\,000$
   * $\text{NodBChop1} = 119\,920$, $\quad \text{NodBChop2} = 120\,380$

   Calcula la señal neta de la fuente aplicando $\text{Net Signal} = (\text{NodAChop1} - \text{NodAChop2}) - (\text{NodBChop1} - \text{NodBChop2})$.

**4.9** Un detector CCD científico de formato $4096 \times 4096$ píxeles se lee a través de un único registro serie y un único conversor analógico-digital (ADC) situado en una esquina del chip.

1. ¿Cuántas transferencias de carga totales (verticales + horizontales) sufre el paquete de electrones del píxel más alejado $(4096, 4096)$ hasta alcanzar el ADC? Si la eficiencia de transferencia de carga por paso es $\text{CTE} = 0.999995$ ($99.9995\%$), ¿qué porcentaje de la carga original llega al conversor? ¿Qué ocurriría si, por daño por radiación en un satélite, la $\text{CTE}$ se degradase a $0.9999$?
2. Si el ADC opera a una frecuencia de lectura de $f_{\text{ADC}} = 200\text{ kHz}$ ($2\times 10^5\text{ píxeles/s}$), calcula el tiempo de lectura (*tiempo muerto*) de una imagen completa. Si se realiza una serie rápida de exposiciones de $t_{\text{exp}} = 5\text{ s}$, ¿qué fracción del tiempo total se dedica realmente a recoger fotones (*ciclo de trabajo*)?

**4.10** Un telescopio reflector de apertura $D = 2.5\text{ m}$ y relación focal $f/10$ lleva acoplado un CCD **iluminado por detrás** (*back-illuminated*, adelgazado a $15\text{ }\mu\text{m}$ de espesor) con píxeles cuadrados de $13.5\text{ }\mu\text{m}$.

1. Calcula la distancia focal $F$, la escala de placa $P$ y la escala por píxel (en $\text{arcsec/píxel}$).
2. En una noche con *seeing* $\text{FWHM} = 0.70''$, ¿cuántos píxeles cubren la $\text{FWHM}$? ¿Se trata de un caso de submuestreo (*undersampling*), buen muestreo o sobremuestreo (*oversampling*)? ¿Qué ocurriría con el muestreo si se activara un *binning* $2\times 2$ en la lectura?
