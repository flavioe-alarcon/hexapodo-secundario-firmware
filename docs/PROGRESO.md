# Estado de Avance y Progreso de Tesis (Semana 13 de 16)

**Proyecto:** Desarrollo de un sistema robótico cooperativo inspirado en insectos para el monitoreo de terrenos accidentados  
**Autores:** Alesky Alcarraz Jaime, Flavio Alarcón Muñoz, Alfredo Francisco Erazo Yalopalin  
**Asesor:** Dante Inga Narváez  
**Última actualización:** 06 de Noviembre de 2026 (Semana 13)

---

## 📊 Resumen Ejecutivo del Estado del Proyecto

| Paquete de Trabajo (EDT) | Descripción | Estado | Responsables principales |
| :--- | :--- | :---: | :--- |
| **EDT 1** (S1-S3) | Revisión bibliográfica, requisitos de diseño (ISO 29148) y normatividad minera | **100% (Completado)** | Todos |
| **EDT 2** (S4-S6) | Diseño mecánico (CAD), electrónico (ECAD) y simulación dinámica en Gazebo | **100% (Completado)** | Alesky / Alfredo / Flavio |
| **EDT 3** (S7-S9) | Fabricación preliminar (impresión 3D, PCBs modulares) e identificación de plantas | **100% (Completado)** | Flavio / Alesky |
| **EDT 4** (S9-S11) | Pruebas de locomoción, ensamble integral y control articular | **100% (Completado)** | Flavio / Alesky / Alfredo |
| **EDT 5** (S11-S14) | Sensado ambiental, integración cooperativa Wi-Fi/UDP y ROS 2 | **90% (Validación física exitosa)** | Alesky (Primario) / Flavio (Secundario) |
| **EDT 6** (S14-S16) | Consolidación de resultados, memoria final en Overleaf y sustentación (S16) | **50% (En redacción activa)** | Todos |

---

## 🎯 Avances Específicos por Robot al Cierre de Semana 13

### 1. Hexápodo Primario (Unidad de Mapeo y Supervisión - Alesky)
* **Hardware:**
  - Chasis Chipo operativo con 18 servos metálicos MG996R y batería Li-ion/LiPo 3S 4500 mAh.
  - Raspberry Pi 5 acoplada vía USB a controladora Pololu Mini Maestro de 18 canales.
  - Sensor RGB-D Orbbec Gemini 2 montado y calibrado con soporte de trayectorias.
  - **Subsistema de Telemetría de Potencia y Sensado de Gas (Validado 18-20/11/2026):**
    - Sensor de corriente de efecto Hall Allegro **ACS758LCB-050B** ($\pm 50\text{ A}$, $40\text{ mV/A}$) conectado en serie con la batería LiPo 3S (Pin `A1`).
    - Sensor de gases semiconductores **MQ-9** (Etanol / Monóxido de Carbono / Combustibles) con lectura analógica en Pin `A0` y alarma digital LM393 en Pin `D2`.
    - Firmware integrado en Arduino Nano (`firmware_mq9_corriente_nano.ino`) emitiendo tramas JSON a 115200 baudios (20 Hz) vía USB (`/dev/ttyUSB0`) hacia la **Raspberry Pi 5** y PC.
    - Herramientas validadas: monitor de consola en RPi (`monitor_sensores_rpi.py`), visor interactivo con osciloscopio en OpenCV (`visor_gas_mq9.py`) y documentación completa en `pruebas/sensor_gas/firmware_mq9_corriente_nano/README.md`.
* **Software y ROS 2:**
  - Repositorio `ros2_ws` sincronizado (último commit: `bd419a4`).
  - Drivers de control en `MasterPololu` (perfiles HOME S2, cinemática y trayectorias de 36 s).
  - Submódulo oficial `OrbbecSDK_ROS2` (v2.10.6) operativo.
  - Paquete `hexapod_mapping` con RTAB-Map configurado para cierre de lazo con odometría visual-inercial.
  - Configuración DDS por FastDDS Ethernet (`fastdds_ethernet.xml`) para enlace directo con la laptop de control.
* **Control Articular Físico, Mapeo y Pruebas de Marcha (Validado 21/11/2026):**
  - **Acceso Remoto Autónomo:** Configurado acceso SSH no interactivo mediante par de llaves criptográficas `ed25519` desde PC hacia la Raspberry Pi 5 (`alesky@10.42.0.1`) sobre el hotspot `aleskypi-5`.
  - **Mapeo Físico de Canales Pololu Mini Maestro (18 Servomotores MG996R):**
    - Pata 1: CH0 (Coxa), CH1 (Fémur), CH2 (Tibia) | Contacto: GPIO 17 BCM.
    - Pata 2: CH3 (Coxa), CH4 (Fémur), CH5 (Tibia) | Contacto: GPIO 27 BCM.
    - Pata 3: CH6 (Coxa), CH7 (Fémur), CH8 (Tibia) | Contacto: GPIO 22 BCM.
    - Pata 4: CH9 (Coxa), CH10 (Fémur), CH11 (Tibia) | Contacto: GPIO 25 BCM.
    - Pata 5: CH12 (Coxa), CH13 (Fémur), CH14 (Tibia) | Contacto: GPIO 24 BCM.
    - Pata 6: CH15 (Coxa), CH16 (Fémur), CH17 (Tibia) | Contacto: GPIO 23 BCM.
  - **Ensayos Articulares Físicos Ejecutados con Éxito:**
    1. *Prueba Coxa 2:* Giro controlado de $+20^\circ$ ($1504\,\mu\text{s} \to 1724\,\mu\text{s} \to 1504\,\mu\text{s}$).
    2. *Prueba de Extensión Amplia Pata 6:* Movimientos independientes y amplios de Fémur 6 ($1700\,\mu\text{s} \to 1200\,\mu\text{s}$) y Tibia 6 ($1300\,\mu\text{s} \to 1850\,\mu\text{s}$) registrando picos de corriente controlados ($0.37\text{ A} - 0.57\text{ A}$).
    3. *Simulación de Marcha en el Aire Pata 6:* 3 ciclos completos de caminata (Vuelo $\to$ Avance $\to$ Descenso $\to$ Propulsión) con monitoreo en tiempo real a 100 Hz del switch de contacto de pie en **GPIO 23 BCM**.
    4. *Retracción y Relajación de Pata 6:* Repliegue hacia el chasis y desenergización de PWM (`target = 0`) para evitar esfuerzos y dejarla libre.
    5. *Simulación de Marcha en el Aire Pata 1:* 3 ciclos completos de caminata en Pata 1 (CH0, CH1, CH2) con supervisión en tiempo real a 100 Hz del switch de contacto de pie en **GPIO 17 BCM** y retorno a neutral.
    6. *Extensión Global y Desenergización:* Prueba de rigidez en postura estrella (18 canales a $1504\,\mu\text{s}$) y posterior corte de pulsos (`target = 0`) para dejar patas libres sin consumo ($0.00\text{ A}$).
    7. *Reemplazo de Servomotor en Fémur 3 (Canal 7):* Detección de pérdida de retención por piñones de nylon blanco desgastados/robados; sustitución por servo metálico y extensión dedicada a $1504\,\mu\text{s}$ para validación de rigidez.
    8. *Marcha Suavizada Anti-Temblor en Pata 3:* Validación experimental de rampa trapezoidal por hardware (`accel = 6`, `speed = 22-24`) y ajuste del tornillo del horn, erradicando la resonancia en la fase de vuelo aéreo en 3 ciclos completos.
    9. *Marcha Bioinspirada con Plegado de Rodilla (Tipo Insecto):* Implementación conjunta de rampa ultra-suave (`accel = 3`, `speed = 14`) y retracción activa de tibia a $1240\,\mu\text{s}$ en vuelo, reduciendo el momento de inercia un $75\%$ y suprimiendo el temblor de parada en el aire.
  - **Fundamentación Cinemática de la Marcha HOME 3 (Postura Semi-extendida):**
    - Identificada y documentada la transición de HOME 2 (agachada, brazo de momento de $153\text{ mm}$, torque de $1.89\text{ N}\cdot\text{m}$ sobrecargando los MG996R) a HOME 3 (semi-extendida, brazo reducido a $36 - 37\text{ mm}$, torque pico en fémur aliviado a $0.46\text{ N}\cdot\text{m}$, reducción de $>75\%$ de esfuerzo).

### 2. Hexápodo Secundario (Unidad Exploradora Ligera - Flavio)
* **Mecánica y Hardware:**
  - Chasis hexagonal en PLA de mínima envolvente con 6 patas articuladas (3 DoF cada una).
  - 18 micromotores N20 1:300 12V con reductora metálica y encoders magnéticos de cuadratura.
  - 6 PCBs modulares idénticas e independientes (ESP32-WROOM-32E + 3x DRV8876).
* **Control Articular en Cascada Validado:**
  - Lazo de corriente (1 kHz), velocidad (100 Hz) y posición (50 Hz).
  - Pines validados y filtrados contra diafonía (`D13` para canal B de encoder, `D5` para inversión de giro).
* **Módulo de Percepción y Gas (ESP32-S3 N16R8):**
  - Streaming UVC MJPEG sobre Wi-Fi SoftAP autónomo (TCP p81) a 8-10 FPS.
  - Telemetría analógica del sensor MiCS-5524 por UDP (p5005 a 20 Hz) con filtro de mediana ($N=5$).
  - Mecanismo *Hot-Plug* con cuadro de espera JPEG (*Standby Frame*) que previene caídas del servidor ante desconexión física.
  - Iluminación de inspección LED direccionable WS2812 (GPIO 48) vía periférico hardware RMT a 10 MHz con control remoto `/light`.
  - **Prueba Física Validada y Exitosa con Raspberry Pi 5 (09/11/2026):** Verificación integral del módulo standalone de cámara (`VALIDADO_EXITOSO_firmware_esp32s3_camara_solo.c` y `VALIDADO_EXITOSO_nodo_camara_solo_raspberry.py`), publicando fluidamente en el tópico ROS 2 Jazzy `/secondary_robot/camera/compressed` y comprobado en tiempo real en RViz 2 y `rqt_image_view`. Robustez comprobada: soporta desconexión física de cámara sin interrumpir el socket TCP ni colgar el microcontrolador.
  - **Validación Integral Wi-Fi STA en Red de Misión Autónoma (14/11/2026):** 
    - Firmware Maestro Integral (`VALIDADO_EXITOSO_firmware_esp32s3_sta_camara_gas_luz.c`) operando en modo Estación (STA) asociado al Hotspot del primario (`aleskypi-5`, IP `10.42.0.1`).
    - Flujo simultáneo validado: Video UVC MJPEG 480x320 a **14.9 FPS estables (TCP 81)**, telemetría de gas MiCS-5524 a **20 Hz (UDP 5005)** y conmutación de luz de inspección WS2812 en GPIO 48 por RMT a 10 MHz (`/light`).
    - Tablero TUI para consola SSH en Raspberry Pi 5 (`monitor_hexapodo.py`) con control interactivo por teclado (`[L]` para luz, `[C]` para calibrar $R_0$).
    - Validación de enlace multirred en laptop mediante adaptador USB TP-Link TL-WN725N (6 ms de latencia al RPi 5 sin perder internet en la tarjeta interna).
    - Operación móvil autónoma validada alimentado por banco de baterías USB portátil.
  - **Herramientas de Graficación y Análisis de Ensayos Integrados (Python y MATLAB - 29/11/2026):**
    - Implementación de [`graficar_camara_gas.py`](file:///c:/Users/ASUS/OneDrive/Escritorio/Todo/Propio/Agentes_Antigravity/RedaccionTesis/pruebas/integradas_camara_gas/graficar_camara_gas.py) y lanzadores de un clic [`iniciar_graficador_camara_gas.bat`](file:///c:/Users/ASUS/OneDrive/Escritorio/Todo/Propio/Agentes_Antigravity/RedaccionTesis/pruebas/integradas_camara_gas/iniciar_graficador_camara_gas.bat) y [`graficar_datos_camara_gas.bat`](file:///c:/Users/ASUS/OneDrive/Escritorio/Todo/Propio/Agentes_Antigravity/RedaccionTesis/graficar_datos_camara_gas.bat).
    - Detección universal de formatos de telemetría: visor en PC (`telemetria_camara_gas_*.csv`, 20 Hz) y supervisor en RPi 5 (`registro_mision_hexapodo.csv`, 5 Hz).
    - Generación de figuras analíticas de 3 paneles a 300 DPI (`*_analisis.png`) para el Capítulo 7 de Resultados.
    - Script equivalente en MATLAB [`graficar_camara_gas.m`](file:///c:/Users/ASUS/OneDrive/Escritorio/Todo/Propio/Agentes_Antigravity/RedaccionTesis/pruebas/integradas_camara_gas/graficar_camara_gas.m) con selector `uigetfile`, `yyaxis` y sincronización `linkaxes`.
  - **Formulación del Subsistema de Relocalización Visual Cooperativa 2D-to-3D:**
    - Arquitectura multi-agente diseñada: El robot secundario se localiza en el mapa 3D previo del primario (`hexapod_mapa.db` de RTAB-Map) mediante emparejamiento de características 2D (cámara UVC) con landmarks métricos 3D (Orbbec Gemini 2) y resolución de pose 6-DoF mediante optimización PnP-RANSAC.

---

## 🚀 Próximos Pasos Inmediatos (Semanas 13 - 14)
1. **Cierre de EDT 5:**
   - Ensayo de campo conjunto: Hexápodo secundario transmitiendo video + gas vía Wi-Fi mientras el hexápodo primario procesa telemetría y ejecuta mapeo con la Orbbec Gemini 2.
   - Calibración intrínseca de la cámara monocular UVC con patrón de ajedrez para fijar la matriz $\mathbf{K}$ requerida por PnP-RANSAC.
2. **Arranque de EDT 6 (Semana 14 a 16):**
   - Redacción intensiva en Overleaf:
     - Volcar los resultados de control del Capítulo 7 (funciones de transferencia identificadas y sintonización PI).
     - Consolidar en el Capítulo 8/9 los mapas de gases y nubes de puntos 3D.
   - Revisión del documento completo con el asesor Dante Inga para la sustentación oral final en **Semana 16**.

---

## 📐 Estado de Ecuaciones y Modelos Matemáticos en Overleaf (`tesis_overleaf/`)

### 1. Ecuaciones ya integradas en Overleaf
- **Cinemática del Hexápodo Primario (integrado el 24/11/2026 desde informe técnico `d929673`):**
  - **Capítulo 3 (`capitulo3NEW1.tex`, Sec. 3.1.1):** Espacio articular $\mathcal{Q}$, configuración de base flotante $\mathcal{C} = SE(3)\times\mathcal{Q}$ (24 DoF), transformaciones homogéneas de cadena abierta, discriminante geométrico de IK, Jacobiano geométrico de posición, trabajo virtual ($\boldsymbol{\tau} = \mathbf{J}^\top\mathbf{f}_p$), número de condición $\kappa_2$, inversa amortiguada DLS y restricciones cinemáticas de contacto puntual en trípode.
  - **Capítulo 6 (`capitulo6NEW1.tex`, Sec. 6.1.5):** Parámetros reales del Xacro (`tab:parametros_xacro_primario`) con desplazamiento lateral de ensamble $b \approx \pm 0.7\text{ mm}$, FK/IK analítica cerrada, Jacobiano factorizado y determinante ($\det \mathbf{J} = -ALM\sin\delta$), familias singulares, comparativa Cero URDF ($\kappa_2 > 615$) vs. `HOME2` ($\kappa_2 \approx 4.06$), aclaración entre cota de simulación ($100\text{ N}\cdot\text{m}$) y límite físico MG996R ($0.98\text{ N}\cdot\text{m}$), volumen alcanzable ($16.23\text{ L}$) y mapeo a pulsos del Pololu Mini Maestro.
  - **Capítulo 7 (`capitulo7NEW1.tex`, Sec. 7.1.2.1):** Validación numérica frente a `RobotModel` ($1.6\times 10^{-16}\text{ m}$ en FK, $2.0\times 10^{-16}\text{ m/rad}$ en Jacobiano, convergencia $100\%$ de IK en 1500 puntos y rango 2 en singularidades).
  - *Nota de coherencia (HOME2 vs. HOME3):* El informe `d929673` analizó `HOME2` (resolviendo el condicionamiento cinemático respecto al Cero URDF), pero físicamente en campo el robot primario evolucionó a `HOME3` (Cap. 7 y Sec. 14 de `CONTEXTO_TESIS.md`) para reducir el brazo de palanca de $153\text{ mm}$ a $36\text{–}37\text{ mm}$ y evitar sobrecarga de torque en los MG996R.
- **Control en Cascada del Secundario (ya presente en Cap. 7):** Funciones de transferencia identificadas ($G_{21}, G_{22}, G_{10}, G_{20}$) y controladores continuos ($PI_{\text{current}}, PI_{\text{vel}}, PI_{\text{pos}}$).
- **Potencia del Primario (ya presente en Cap. 6):** Energía requerida ($43.56\text{ Wh}$) y capacidad mínima ($3924\text{ mAh}$).
- **Sensado Ambiental y Filtrado Digital — MiCS-5524 y MQ-9 (integrado el 24/11/2026):**
  - **Capítulo 3 (`capitulo3NEW1.tex`, Sec. 3.2.1):** Ley de potencias de Wolkenstein--Clifford ($C = A(R_s/R_0)^B$), despeje log-log de $(A, B)$, divisor resistivo, ecuación cerrada $V_{\text{out}} \to \text{ppm}$, indicadores $\text{Ratio}_{\text{asc}}$ e $I_{\text{gas}}$, sustento de calibración *zero-gas reference* (Bârsan & Weimar 2001; Burgués & Marco 2018/2020) y formulación de 2 ramas paralelas de filtrado (Mediana móvil $N$ y EMA $\alpha$).
  - **Capítulo 6 (`capitulo6NEW1.tex`, Sec. 6.2):**
    - *Primario (MQ-9 + Arduino Nano):* Alimentación continua a $5.00\text{ V}$, $R_L = 10.0\text{ k}\Omega$, calibración en aire limpio con $M=250$ y $(R_s/R_0)_{\text{aire}}=9.80$, constantes del datasheet ($\text{CO}$: $A=599.65, B=-2.244$, rango $10\text{–}1000\text{ ppm}$; Etanol: $A=7630.00, B=-2.322$, rango $1000\text{–}5000\text{ ppm}$), ecuaciones $V_{\text{out}} \to \text{ppm}$, filtrado Mediana ($N=5$) + EMA ($\alpha=0.20$), persistencia EEPROM y tara basal sin banda muerta rígida.
    - *Secundario (MiCS-5524 + ESP32-S3):* Depuración de matriz morfológica (solo MiCS-5524 para $\text{CO}$ y etanol), calibración basal unipuntual $R_0$ en aire limpio ($M=30$), constantes del datasheet SGX 1084 ($\text{CO}$: $A=4.41, B=-1.187$, rango $1\text{–}1000\text{ ppm}$; Etanol: $A=1.60, B=-1.549$, rango $10\text{–}500\text{ ppm}$), ecuaciones $V_{\text{out}} \to \text{ppm}$, límite de saturación eléctrica del ADC ($R_{s,\min}=484.9\,\Omega$ a $3.142\text{ V}$) y filtros paralelos ($N=5$, $\alpha=0.20$) para régimen *stop-and-measure*.
  - **Capítulo 7 (`capitulo7NEW1.tex`):**
    - *Secundario (MiCS-5524):* Calibración basal en aire limpio ($R_0 \in \{3.93, 4.45, 5.22\}\text{ k}\Omega$), tabla comparativa de las 2 ramas paralelas frente a señal cruda, gráfica experimental hasta saturación del ADC en $3.142\text{ V}$ y recuperación sin histéresis.
    - *Primario (MQ-9, integrado 29/11/2026 en commit `d53c8a8`):* Subsección `subsec:resultados_gas_primario` con comparativa de filtros a $5\text{ cm}$ (Raw $2.77\text{ ppm}$, Media $2.70\text{ ppm}$, EMA $2.61\text{ ppm}$) y ensayos de etanol a $5$, $10$ y $15\text{ cm}$ ($17.1\text{ ppm}$ / $0.184\text{ V}$, $2.9\text{ ppm}$ / $0.162\text{ V}$, $4.7\text{ ppm}$ / $0.165\text{ V}$) explicando la relación potencial $V_{\text{out}} \to \text{ppm}$ y la advección a $15\text{ cm}$.

### 2. Ecuaciones y modelos integrados en el cierre técnico (26/11/2026) y apartados reservados
1. **Subsistema Mecánico y Locomoción (Integrado en Cap. 3, Cap. 6 y Cap. 7):**
   - Cinemática directa e inversa cerrada del **Hexápodo Secundario** (nominal $30:60:110\text{ mm}$ y geometría CAD exacta de `ROBOT_ESAMBLE_alfred_mejorado`: $L_1=50.00\text{ mm}$, $h_1=6.05\text{ mm}$, $d=-0.071\text{ mm}$, $L_2=60.00\text{ mm}$, $L_3=104.42\text{ mm}$, $\gamma=20.38^\circ$, orígenes de montaje $J_0$ de las 6 patas y límites $\pm 90^\circ$), más validación numérica en Cap. 7 ($\le 0.001\text{ mm}$ vs. Fusion, $\le 4\times 10^{-12}\text{ rad}$ en $20{,}000$ poses).
   - Margen de Estabilidad Estática (ESM) en polígono trípode (Cap. 3 y Cap. 6): instanciado en `HOME3` del Primario ($S_{\text{ESM}}(0)=74.04\text{ mm}$, $z_{\text{CoM}}=90\text{ mm}$, $S_{\text{ESM}}(12\%)=63.24\text{ mm}$). *Apartado reservado en Cap. 6 para $z_{\text{CoM}}$ y apoyos del Secundario.*
   - Generador de trayectoria de balanceo (*swing*: escalado quíntico + curva de Bézier cúbica en Cap. 3 y Cap. 6 con $h_{\text{lift, prim}}=12.0\text{ cm}$). *Apartado reservado en Cap. 6 para $h_{\text{lift, sec}}$ experimental.*
   - Par estático en peor caso (Cap. 6): Primario ($m_1=3.6\text{ kg}$): justifica migración `HOME2` ($1.804\text{ N}\cdot\text{m} > 0.98\text{ N}\cdot\text{m}$) $\to$ `HOME3` ($0.430\text{ N}\cdot\text{m}$); Secundario ($m_2=1.5\text{ kg}$ frente a $\tau_{\text{stall}}=0.127\text{ N}\cdot\text{m}$ de Pololu HPCB $100:1$): brazo crítico $l_{f,\max}=25.9\text{ mm}$.
2. **Subsistema de Control en Cascada — Secundario (Integrado en Cap. 3, Cap. 6 y Cap. 7):**
   - Modelo electromecánico DC, leyes discretas PI con anti-saturación y asignación de polos en Cap. 3.
   - Conversión `PCNT` ($2800\text{ cuentas/rev}$, ventana $20\text{ ms}$), sensado `IPROPI` ($3.0\text{ V/A}$, $I_{\text{TRIP}}=1.1\text{ A}$), envolvente trapezoidal `PLIMIT`, compensaciones `FRICI`/`FRICB`/`FMAP`/`GRAV`/`GRAV2`, `dither` ($\pm 10\%$ a $80\text{ Hz}$), tabla de ganancias en `MOD_DRV` (Cap. 6) y tabla de frecuencias de cruce/MF (Cap. 7).
3. **Subsistema de Navegación, Percepción y Cooperación — Primario / UVC (Integrado en Cap. 3 y Cap. 6):**
   - Odometría planar, filtro propioceptivo de 9 estados + EKF (`robot_localization`), modelo *Pinhole* con matriz $\mathbf{K}$ simbólica de la cámara UVC y formulación **PnP-RANSAC** para relocalización cooperativa 2D-to-3D.
4. **Subsistema Eléctrico y Potencia — Secundario (Integrado preliminarmente + apartado reservado en Cap. 6):**
   - Presupuesto preliminar de potencia ($120.9\text{ W}$ / $150\text{ W}$ diseño, $I_{\text{bat}}\approx 11.6\text{ A}$ en $4\text{S}$) y regulación `PCBicho` $6\times\text{MP1584}$ + `AP63205` + `TLV75733P`. *Apartado reservado para modelo/capacidad/autonomía de batería $4\text{S}$ y mediciones térmicas.*
5. **Actualización de Sensado de Gases, NVS, Banda Muerta $3\sigma$ y Citas DSP (26–30/11/2026):**
   - **Overleaf (`main`, commits `b553b1d` y `042041e`):** Se añadieron en Cap. 3 el criterio $3\sigma$ de ruido basal/LOD (`Currie1995_IUPAC`, `BurguesMarco2018_LOD`) y las citas DSP para mediana móvil (`GallagherWise1981_Median`) y filtro IIR EMA (`OppenheimSchafer2010_DSP`, `Burgues2020_GasMapping`); en Cap. 6 la persistencia NVS (`Preferences.h`), banda muerta del 8% ($R_s/R_0 \ge 0.92$) y telemetría híbrida (`UDP:5005` + `HTTP:80`); y en Cap. 7 la validación experimental de NVS ($R_0 = 2496.4\,\Omega$, $V_{\text{clean}} \approx 1.24\text{ V}$) y supresión de falsas alarmas a $0.0~\mathrm{ppm}$.
   - **Firmware y Herramientas:** Firmware solo-Serial anti-*Brownout* en `COM12` (`firmware_mics5524_serial.ino`, NVS `R0 = 2235.2` $\Omega$), respaldo en Arduino Nano (`COM15`, EEPROM), limpiador/graficador estilo MATLAB (`graficar_csv_gas_recortado.py`) y comparador EMA (`comparar_csv_ema.py`).
6. **Pendientes experimentales de campo/laboratorio:** Resultados gráficos del MQ-9 en Cap. 7 y completado de los 4 apartados reservados conforme se midan físicamente.
