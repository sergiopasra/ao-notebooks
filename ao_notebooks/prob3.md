# Tema 3

**3.1** Adoptando para un lugar de observación el siguiente valor para el parámetro de Fried: $r_0(\lambda_0=0.5\mu m) = 10 \ \mathrm{cm}$ y su dependencia habitual con la longitud de onda, ¿cuál será el *seeing* con el que se observaría en el óptico (λ = 500 nm) y el infrarrojo cercano, (λ = 2.0 μm)? 

Determinar a qué longitud de onda la difracción comienza a dominar para un telescopio de diámetro D = 2 m.

**3.2** El telescopio William Herschel (WHT) del Observatorio del Roque de Los Muchachos (La Palma) tiene un diámetro de 4.2 m y una relación focal f = 10.94 en el foco Cassegrain.

Calcular:

* Las dimensiones mínimas que debe tener un detector acoplado al foco Cassegrain para poder obtener una imagen completa de una galaxia de 1´x 2´de tamaño aparente.
* ¿Qué tamaño debe tener cada pixel del detector utilizado para no perder resolución espacial si el seeing es de 0.5″?
* Si se observa en el IR ¿necesitaríamos modificar algún parámetro del detector?

**3.3** Se dispone de un telescopio reflector de apertura $D = 250\text{ mm}$ y relación focal $f/5$, equipado con dos oculares de distancias focales $F_{\text{OC},1} = 25\text{ mm}$ y $F_{\text{OC},2} = 40\text{ mm}$.

1. Calcula la distancia focal del objetivo, el aumento $M$ y la pupila de salida $d_S$ para cada ocular. Si el diámetro máximo de la pupila del ojo humano adaptado a la oscuridad es de unos $7\text{ mm}$, ¿con cuál de los dos oculares se pierde luz?
2. En condiciones óptimas de observación visual, ¿cuál es la magnitud límite teórica que alcanza este telescopio?
3. Se desea observar visualmente una estrella de magnitud visual fuera de la atmósfera $m_0 = 13.0$ desde un observatorio de latitud $\phi = +40^\circ$ donde el coeficiente de extinción atmosférica en el filtro $V$ es $K_V = 0.20\text{ mag/masa de aire}$. ¿Cuál es la **distancia cenital máxima** $z_{\max}$ a la que podrá distinguirse la estrella? Si la estrella tiene declinación $\delta = -10^\circ$, ¿alcanzará en su culminación superior la altura suficiente para ser observada?

**3.4** Se comparan dos telescopios reflectores con el mismo diámetro $D = 2.0\text{ m}$ pero distinta configuración óptica:
* **Telescopio A**: foco primario con relación focal $f/3$.
* **Telescopio B**: foco Cassegrain (diseño Ritchey-Chrétien) con relación focal $f/9$.

1. Calcula la distancia focal $F$ y la escala de placa $P$ (en $\text{arcsec/mm}$) de cada telescopio.
2. Se observa una galaxia extensa de tamaño angular $2'\times 2'$ y brillo superficial uniforme. ¿Cuál es el tamaño lineal (en $\text{mm}$) de la imagen de la galaxia en el plano focal de cada telescopio? ¿En cuál de los dos es mayor la densidad de energía (energía por unidad de área) en el plano focal y en qué factor?
3. Si el espejo secundario del Telescopio B produce una ocultación central circular de diámetro $d_{\text{sec}} = 0.60\text{ m}$, ¿qué porcentaje del área colectora efectiva se pierde respecto al espejo primario completo? ¿Cómo afecta esto al tiempo de exposición necesario para alcanzar el mismo número de fotones de una estrella puntual que sin ocultación?

**3.5** El Gran Telescopio Canarias (GTC, $D = 10.4\text{ m}$, Observatorio del Roque de los Muchachos, $\phi = +28^\circ 45'$) utiliza un diseño Ritchey-Chrétien sobre una montura **altacimutal**.

1. Se observa una estrella de coordenadas ecuatoriales $\alpha = 18^\text{h}\,30^\text{m}$, $\delta = +38^\circ 47'$ en dos instantes de la noche: cuando su ángulo horario es $H_1 = -2^\text{h}$ (antes de culminar) y cuando es $H_2 = +2^\text{h}$ (después de culminar).
   * Calcula el Tiempo Sidéreo Local ($\text{TSL}$) en ambos instantes.
   * Calcula el ángulo paraláctico $Q$ en $H_1$ y en $H_2$. ¿Cuánto ha rotado el campo en el plano focal durante esas 4 horas sidéreas?
2. ¿Cómo varía la distancia cenital $z$ de la estrella entre el meridiano ($H = 0^\text{h}$) y $H_2 = +2^\text{h}$? Si la estrella se observara a $z_0 = 70^\circ$ debido a la refracción atmosférica ($K \approx 60''$), ¿cuál sería el desplazamiento aparente en altura respecto a su posición verdadera?

**3.6** Se quiere resolver un sistema binario cuyas componentes están separadas físicamente $50\text{ UA}$ y se encuentran a una distancia de la Tierra correspondiente a una paralaje anual $p = 0.020''$.

1. Calcula la separación angular $\theta_{\text{bin}}$ (en segundos de arco) entre ambas estrellas.
2. Se observa en el óptico ($\lambda = 550\text{ nm}$) con un telescopio terrestre de $D = 8.2\text{ m}$ (como uno de los telescopios del VLT):
   * ¿Cuál es la resolución angular teórica (criterio de Rayleigh) y la $\text{FWHM}$ del disco de Airy? ¿Podría resolver el sistema binario en el límite de difracción?
   * Si el parámetro de Fried en el cenit a $\lambda = 550\text{ nm}$ es $r_0 = 14\text{ cm}$, ¿cuál es la resolución real limitada por *seeing*? ¿Se resuelve el sistema sin óptica adaptativa?
3. Para recuperar el límite de difracción mediante óptica adaptativa clásica se necesita una estrella de referencia dentro del ángulo isoplanático $\theta_0 = r_0 / H$. Si la capa turbulenta dominante está a $H = 10\text{ km}$, calcula $\theta_0$ en segundos de arco a $\lambda = 550\text{ nm}$ y compáralo con el caso de observar en el infrarrojo cercano ($\lambda = 2.2\text{ }\mu\text{m}$, recordando cómo escala $r_0$ con $\lambda$).
4. Compara este escenario con observar el mismo sistema desde el espacio con el **James Webb Space Telescope** ($D = 6.5\text{ m}$) a $\lambda = 2.2\text{ }\mu\text{m}$.

**3.7** El telescopio **Vera Rubin (LSST)** ($D = 8.4\text{ m}$, diseño anastigmático de tres espejos tipo Paul-Baker) tiene una relación focal muy rápida, $f/1.23$, optimizada para cartografiar grandes áreas del cielo.

1. Calcula la distancia focal efectiva $F$ y la escala de placa $P$ del telescopio.
2. Si el *seeing* típico del observatorio es $\text{FWHM}_{\text{seeing}} = 0.70''$, ¿qué tamaño máximo de píxel (en $\mu\text{m}$) debería tener el detector para muestrear correctamente la PSF según el criterio de Nyquist en régimen limitado por *seeing*?
3. Si en lugar de estar limitado por *seeing* se observara desde el espacio en el límite de difracción a $\lambda = 500\text{ nm}$ con un telescopio de $D = 1.2\text{ m}$ (como el diseño Korsch de *Euclid*) y focal $F = 24.5\text{ m}$, ¿cuál sería el tamaño de píxel necesario para cumplir Nyquist en difracción?