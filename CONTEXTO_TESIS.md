# Base de Conocimiento y Contexto del Proyecto de Tesis

> **Documento de Contexto Compartido para Agentes y Sesiones de Chat**  
> **Ubicación:** Raíz del proyecto `RedaccionTesis`  
> **Fecha de actualización:** Octubre 2026 (Semana 9 de ejecución)

---

## 1. Identificación del Proyecto Académico

- **Institución:** Universidad de Ingeniería y Tecnología (UTEC)
- **Carrera Profesional:** Ingeniería Mecatrónica
- **Título de la Tesis:** *DESARROLLO DE UN SISTEMA ROBÓTICO COOPERATIVO INSPIRADO EN INSECTOS PARA EL MONITOREO DE TERRENOS ACCIDENTADOS*
- **Modalidad:** Proyecto Final de Carrera (Tesis de Pregrado)
- **Autores:**
  - Aleskyjubinsl Alcarraz Jaime
  - Flavio Alarcon Muñoz
  - Alfredo Francisco Erazo Yalopalin
- **Asesor:** Dante Inga Narváez
- **Año / Ubicación:** Lima - Perú, 2026

---

## 2. Problemática, Justificación y Marco Normativo

### 2.1 Problemática
En entornos subterráneos y espacios confinados (galerías mineras subterráneas, estructuras colapsadas por sismos, incendios o derrumbes), el personal técnico se expone a atmósferas potencialmente letales debido a:
- Deficiencia de ventilación y falta de oxígeno ($O_2$).
- Acumulación de gases nocivos provenientes de voladuras y motores diésel de maquinaria pesada (*jumbos*, *scooptrams*, camiones): Monóxido de Carbono ($CO$), Dióxido de Carbono ($CO_2$), Óxidos de Nitrógeno ($NO$, $NO_2$, $NO_x$) y Sulfuro de Hidrógeno ($H_2S$).
- Terrenos irregulares, inestables y con pendientes de hasta el 12 %, con secciones transversales reducidas.
- Prácticas actuales de inspección humana presencial con detectores portátiles, que exponen vidas humanas a intoxicaciones agudas y accidentes fatales (ej. accidente en mina Yanaquihua, Arequipa).

### 2.2 Justificación Técnica y Social
- **Concepto "No-Entry" en Entornos Confinados y Hostiles:** Evitar el ingreso de seres humanos a zonas ciegas no ventiladas antes de una verificación certera y segura. Esto abarca faenas de minería subterránea, zonas de derrumbe tras sismos o deslizamientos, y escenarios post-incendio o colapso estructural con atmósferas y ventilación comprometidas.
- **Enfoque Cooperativo Multirrobot:** Combinar una plataforma principal de procesamiento/mapeo con un agente explorador ligero de envolvente mínima capaz de penetrar en ramales, escombros y oquedades estrechas inaccesibles para robots convencionales o personas.
- **Compromiso Ético y ODS:** Alineado con la Ley N° 29783 (Seguridad y Salud en el Trabajo), el D.S. N° 024-2016-EM, el ODS 3 (Salud y Bienestar) y democratización tecnológica para la pequeña minería y brigadas de rescate mediante prototipado de bajo costo.

### 2.3 Marco Normativo y Estándares
- **D.S. N° 024-2016-EM (MINEM):** Reglamento de Seguridad y Salud Ocupacional en Minería (Art. 30, 246, 250, 254; límites del Anexo 15).
- **Directiva Europea 2017/164:** Valores límite indicativos de exposición profesional (IOELVs).
- **Supervisión OSINERGMIN / SUNAFIL:** Criterios de trazabilidad, registro auditable con sello de tiempo y posición espacial.
- **IEC 60529:** Estanqueidad requerida objetivo de IP65 contra polvo y humedad.

---

## 3. Metodología de Desarrollo Mecatrónico

1. **VDI 2206 (Modelo en V):**
   - Macro-ciclo que rige el proyecto: Nivel de Sistema (clarificación de requerimientos) $\to$ Descomposición en Subsistemas (mecánico, electrónico, software) $\to$ Base (diseño de detalle, simulación, prototipado) $\to$ Fase ascendente de integración, verificación progresiva y validación funcional en laboratorio.
2. **ISO/IEC/IEEE 29148:**
   - Estandarización de requerimientos cuantitativos, unívocos y verificables con márgenes de tolerancia numéricos.
3. **VDI 2225 Blatt 3 (Evaluación Multicriterio Técnico-Económica):**
   - Matriz ponderada de valor de uso ($g \in [1, 5]$, calificación $p \in [0, 4]$, índice adimensional $X_i \le 1.0$).
   - **Selección de Arquitectura Global:** Se evaluaron tres variantes:
     - A1: UGV único (Puntaje: 0.7875)
     - **A2: Configuración Cooperativa UGV + Explorador Terrestre Ligero (Puntaje: 0.7988) — SELECCIONADA**
     - A3: UGV + Explorador Ligero Aéreo/otro (Puntaje: 0.7245)

---

## 4. Requerimientos Numéricos del Sistema (ISO 29148)

| Parámetro | Valor Límite / Requerimiento | Justificación / Norma |
| :--- | :--- | :--- |
| **Ancho operativo en reposo** | $< 0.50\text{ m}$ | Maniobrabilidad en pasos peatonales mineros (norma exige mínimo $1.0\text{ m}$) |
| **Despeje vertical del suelo** | $\ge 15.0\text{ cm}$ | Franquear escombros y desniveles sin colisión de panza |
| **Distribución de masa de patas** | $< 45\text{ \%}$ de la masa total | Evitar desestabilización del centro de masa en la marcha |
| **Torque de motor secundario** | No exceder $\tau_{stall} = 0.0765\text{ N}\cdot\text{m}$ | Límite del motor DC N20 (12V, 1:300) para evitar bloqueo |
| **Tolerancia dimensional CAD/FDM**| $\pm 0.2\text{ mm}$ | Ajustes precisos en articulaciones y ejes |
| **Tiempo de iteración de piezas** | $< 24.0\text{ horas}$ | Velocidad de prototipado rápido en laboratorio |
| **Presupuesto de manufactura física**| $\le \text{S/. } 75.00\text{ PEN}$ | $< 15\text{ \%}$ del presupuesto asignado al proyecto |
| **Autonomía continua mínima** | $T_{op} \ge 1.0\text{ hora}$ ($FS = 1.25$) | Capacidad de ejecutar misiones completas desconectadas |

---

## 5. Diseño y Arquitectura de las Unidades Robóticas

El sistema está compuesto por dos unidades hexápodas complementarias con marcha en trípode (*tripod gait* con polígonos de estabilidad triangular simétricos):

### 5.1 Hexápodo Primario (Unidad Principal de Procesamiento y Cartografía)

- **Propósito:** Nodo seguro, cartografía 3D, navegación autónoma, supervisión y almacenamiento de bitácoras.
- **Base Mecánica:** Arquitectura open-source *Chipo* (*MakeYourPet/hexapod*), con adaptaciones de rigidización y ensamble en PLA.
- **Actuadores:** 18 servomotores metálicos de alto torque **MG996R** ($\approx 10\text{ kg}\cdot\text{cm}$ a 6V).
- **Extremidades Distales (Foot tip):** Cavidad articulada con un interruptor pulsador (*push button*) como final de carrera para contacto discreto, cubierto con funda elastomérica de goma.
- **Computador de a Bordo:** **Raspberry Pi 5 (8 GB RAM)**.
- **Controlador de Servos:** **Pololu Mini Maestro de 18 canales** (comunicación USB con la Raspberry Pi).
  > *Nota de diseño crítica:* Se reemplazó el combo original ESP32 + 2x PCA9685 debido a severo *jitter*, falta de torque e inestabilidad de pulsos PWM.
- **Sistema de Percepción y Mapeo:**
  - Cámara de profundidad **Orbbec Gemini 2** (USB 3.0, profundidad 0.15 a 10.0 m, FOV $91^\circ \times 66^\circ$, IMU de 6 DoF integrada).
  - IMU secundaria BMI160, sensor de distancia ToF VL53L5CX.
- **Sensores Ambientales:** Sensor electroquímico de gases **MQ-9** (CO y gases combustibles) acondicionado a través de un conversor ADC hacia la Raspberry Pi.
- **Sistema de Potencia:**
  - Batería LiPo / Li-ion **3S (11.1V nominal, 12.6V máx), 4500 mAh, 25C**.
  - Potencia continua: $34.85\text{ W}$, potencia pico: $85.55\text{ W}$.
  - Convertidor Buck DC-DC 1 (11.1V $\to$ 5.1V, 5A continuo, $\eta \ge 92\%$) para Raspberry Pi 5 y cámara Orbbec.
  - Convertidor Buck DC-DC 2 (11.1V $\to$ 6.0V, 10A continuo / 15A pico, $\eta \ge 90\%$) exclusivo para los servos MG996R.
  - **Monitoreo de Corriente y Potencia Total (Allegro ACS758LCB-050B):** Mide el amperaje neto en serie con la batería LiPo. **REGLA DE SEGURIDAD:** Prohibida la conexión analógica directa a GPIOs de Raspberry Pi 5 (3.3V no tolerante a 5V y sin ADC). El sensado analógico lo ejecuta un **Arduino Nano como co-procesador ADC esclavo** a 5V nativo, transmitiendo telemetría por USB Serial hacia ROS 2 (`/chipo/battery_state`).
- **Pila de Software (ROS 2 Humble / Jazzy):**
  - **Árbol TF:** `map` $\xrightarrow{RTAB-Map}$ `odom` $\xrightarrow{EKF}$ `base_link` $\xrightarrow{URDF}$ `camera_link`.
  - **Odometría:** `rgbd_odometry` + IMU fusionadas con Filtro de Kalman Extendido (`robot_localization`).
  - **SLAM 2D/3D:** `rtabmap_ros` con cierre de lazo (*loop closure*).
  - **Navegación:** `Nav2` (costmaps globales y locales, Behavior Trees, tópicos `/cmd_vel`).
  - **Locomoción:** Nodo cinemático generador de patrón trípode hacia Pololu Maestro.

---

### 5.2 Hexápodo Secundario (Unidad Exploradora de Envolvente Mínima)

- **Propósito:** Acceso a cavidades estrechas, grietas y ramales ciegos de alto riesgo.
- **Estructura y Chasis:**
  - **Chasis hexagonal** en PLA (infill 8% grid, 3 perímetros).
  - *Nota de diseño crítica:* Se migró de un chasis rectangular inicial a uno hexagonal para eliminar las interferencias y colisiones mecánicas interarticulares entre patas contiguas.
  - Cunas de soporte con doble apoyo mecánico para motores N20 (frontal y auxiliar posterior) y barrenos de 2.8 mm para autorroscado de pernos M3x18.
- **Cinemática Articular (3 DoF por pata):**
  - Relación paramétrica biomimética: Coxa ($1x = 30\text{ mm}$), Fémur ($2x = 60\text{ mm}$), Tibia ($3x = 90\text{ mm}$).
  - Relación Fémur:Tibia de 4:6 (2:3), evaluada como óptima para compacidad y elevación.
- **Actuadores:** 18 micromotores **DC N20 con reductora 1:300 (12V, 300 RPM)** con encoders de cuadratura magnéticos integrados.
- **Acople:** Cubo intermedio en PLA con tolerancia de interferencia de $0.1\text{ mm}$ respecto al eje tipo "D" de 3 mm.
- **Electrónica Modular Distribuida:**
  - **1 placa PCB a medida por cada pata (total: 6 placas modulares idénticas e independientes):**
    - **Microcontrolador:** **ESP32-WROOM-32E (16 MB Flash)** por pata.
    - **Puente H:** 3x **DRV8876** (HTSSOP-16 con *thermal pad* soldado a plano de tierra; límite por hardware a 1.1A; pin `IPROPI` a entradas analógicas ADC; señal `nFAULT` unificada a `IO4`).
    - **Interfaz de programación:** Puerto USB-C con puente USB-UART **CP2102N** (QFN-28) y circuito de auto-flasheo (transistores a EN/IO0).
    - **Alimentación:** LDO AMS1117-3.3 (lógica) y bornera de potencia de 12V aislada para los motores (`V_MOT`).
    - **Conectores:** 3x conectores JST-SH de 6 pines para encoders y motor.
- **Control Articular en Cascada (3 Lazos Anidados):**
  1. **Lazo interno de corriente (1 kHz PWM):**
     - Muestreo ADC DMA continuo a $200\text{ kS/s}$ en bloques de 200 muestras ($1\text{ ms}$).
     - Consumido a $\approx 100\text{ Hz}$.
  2. **Lazo intermedio de velocidad:** Actualización a $100\text{ Hz}$ sobre ventana de $50\text{ ms}$.
  3. **Lazo externo de posición:** Actualización a $50\text{ Hz}$ ($20\text{ ms}$) empleando el periférico por hardware **PCNT** (*Pulse Counter*) del ESP32 sin carga para el CPU.
  - **Telemetría:** Salida UART/USB a $460800\text{ baudios}$ a $100\text{ Hz}$ para sintonización en tiempo real.

---

## 6. Resultados Preliminares y Modelado Dinámico (Al Cierre de Semana 9)

### 6.1 Identificación de Plantas Experimentales (Motor N20)

| Lazo | Función de Transferencia Seleccionada | Ajuste (\%) | Criterio de Selección |
| :--- | :--- | :--- | :--- |
| **Corriente** | $G_{22}(s) = \frac{0.001184s^2 + 1.441s + 2.325}{s^2 + 904.4s + 3996}$ | **86.5 %** | Superior al modelo alternativo $G_{21}$ (71.1 %). |
| **Velocidad** | $G_{10}(s) = \frac{998.5}{s + 1.545}$ | **97.5 %** | Primer orden; casi idéntico ajuste que segundo orden (97.9 %) pero con drástica reducción de operaciones en microcontrolador. |
| **Posición** | $G_{10}(s)$ (Primer orden) | **99.1 %** | Óptimo para implementación digital en ESP32 frente al modelo de segundo orden (100 %). |

### 6.2 Controladores PI Sintonizados y Parámetros Dinámicos

| Controlador | Ecuación $PI(s)$ | $t_r$ (subida) | $t_s$ (asentamiento) | $M_p$ (sobreimpulso) | $e_{ss}$ (error estacionario) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Corriente / Duty Cycle** | $PI_{current}(s) = \frac{8.832s + 80090}{s}$ | $0.0181\text{ s}$ | $0.0671\text{ s}$ | **0 %** | $1.38\text{ \%}$ |
| **Velocidad / Corriente** | $PI_{vel}(s) = \frac{0.0284s + 0.01392}{s}$ | $0.0630\text{ s}$ | — | **0 %** | $2.79\text{ \%}$ |
| **Posición / Velocidad** | $PI_{pos}(s) = \frac{6.166s + 3192}{s}$ | $0.0170\text{ s}$ | $0.0998\text{ s}$ | $13.53\text{ \%}$ | $0.40\text{ \%}$ |

- **Desempeño en Pruebas Físicas:**
  - El triple lazo en cascada demostró alta estabilidad en lazo cerrado sobre los motores N20 físicos.
  - El lazo de corriente modula con picos de PWM de hasta $\approx 40\text{ \%}$.
  - El lazo de posición absorbe el ruido de cuantificación de los encoders y tolerancias mecánicas de la reductora, garantizando fidelidad postural sin sobrecalentamiento.

---

## 7. Plan de Trabajo, Cronograma (16 Semanas) y Ruta Crítica

### 7.1 Estado de las EDT (Estructura de Desglose de Trabajo)

- **EDT 1: Planificación, marco regulatorio y requisitos (S1-S3):** ✅ **Ejecutado (100 %)**
- **EDT 2: Diseño tecnológico y simulación de subsistemas (S4-S6):** ✅ **Ejecutado (100 %)**
- **EDT 3: Manufactura preliminar, prototipado y sintonización de bajo nivel (S7-S9):** ✅ **Ejecutado (100 %)**
- **EDT 4: Pruebas de locomoción, ensamble integral y control (S9-S11):** 🟡 **En curso / Próximo hito**
  - S9-S10: Pruebas dinámicas de locomoción del primario con Pololu y ensamble completo del secundario sobre chasis hexagonal.
  - S10-S11: Despliegue de firmware en las 6 placas ESP32 y sintonización en contacto con terreno.
- **EDT 5: Sensado ambiental, integración cooperativa y pruebas de laboratorio (S11-S14):** ⏳ **Programado**
  - S11-S12: Conexión y calibración de cámara de gases del sensor MQ-9 vía ADC.
  - S12-S13: Enlace Wi-Fi / UDP, odometría visual-inercial y RTAB-Map SLAM en ROS 2.
- **EDT 6: Consolidación de resultados, memoria final y sustentación (S14-S16):** ⏳ **Programado**
  - S14-S15: Campaña experimental completa de exploración en laboratorio y redacción de memoria final.
  - S16: Sustentación y defensa oral formal de la tesis.

### 7.2 Diagrama de la Ruta Crítica
$$\text{Ensamble (S9–S10)} \longrightarrow \text{Control (S10–S11)} \longrightarrow \text{Sensado MQ-9 (S11–S12)}$$
$$\downarrow$$
$$\text{Sustentación (S16)} \longleftarrow \text{Validación (S14–S15)} \longleftarrow \text{Integración SLAM/Wi-Fi (S12–S13)}$$

### 7.3 Estrategias de Mitigación de Riesgos
1. **Ejecución en paralelo en S9:** Concluir pruebas de locomoción del primario en paralelo al ensamble del secundario.
2. **Modularidad 100 % de la PCB del secundario:** Al tener 6 placas idénticas (una por pata), cualquier daño en un DRV8876 o ESP32 se repara de inmediato sustituyendo la placa sin paralizar las pruebas globales.
3. **Holgura en Semana 15:** Buffer temporal para absorber desvíos de calibración, blindando la Semana 16 para la sustentación.

---

## 8. Bitácora de Validación Experimental de Motores N20 y DRV8876 (Semana 9)

### 8.1 Asignación de Pines Validada en Prototipo Físico (ESP32 DevKit V1)
| Articulación | Motor N20 | Señales PWM (LEDC) | Corriente (ADC1) | Encoders (Cuadratura) |
| :--- | :--- | :--- | :--- | :--- |
| **Coxa** | Motor 1 | IN1: **GPIO 21 (D21)**<br>IN2: **GPIO 5 (D5)** *(Migrado de D19)* | CS: **GPIO 36 (VP)** | C1: **GPIO 32 (D32)**<br>C2: **GPIO 33 (D33)** |
| **Fémur** | Motor 2 | IN1: **GPIO 18 (D18)**<br>IN2: **GPIO 17 (D17)** | CS: **GPIO 39 (VN)** | C1: **GPIO 25 (D25)**<br>C2: **GPIO 13 (D13)** *(Migrado de D26)* |
| **Tibia** | Motor 3 | IN1: **GPIO 16 (D16)**<br>IN2: **GPIO 4 (D4)** | CS: **GPIO 34 (D34)** | C1: **GPIO 27 (D27)**<br>C2: **GPIO 14 (D14)** |

### 8.2 Lecciones y Errores Críticos Resueltos en Laboratorio
- **Falla en D19:** El pin GPIO 19 del ESP32 no suministraba nivel alto hacia el DRV8876. Se reasignó a **D5**, logrando conmutación de puente H simétrica y freno activo.
- **Diafonía por Encoders en Paralelo (D25 y D26):** Los jumpers paralelos provocaban acoplamiento capacitivo entre las señales de alta frecuencia de la reductora 1:300, eliminando el desfase de 90° e impidiendo distinguir el sentido de giro. Se resolvió separando físicamente el canal B hacia **D13**, restableciendo la lectura bidireccional x4 perfecta.
- **Diferencia entre DRV8876 Verde y Rojo (`DRV887*` MJKDZ):**
  - La placa verde integra MOSFET P de protección contra inversión de polaridad en VM; la roja carece de él.
  - La serigrafía de salidas de potencia está invertida entre ambas placas: en la verde `OUT1` es el pin 3 y `OUT2` el pin 4; en la roja `OUT2` es el pin 3 y `OUT1` el pin 4.
- **Herramientas de automatización integradas:** Se configuró `arduino-cli` en la raíz para compilación y carga automática por terminal en `COM11`, junto con scripts Python (`pyserial`) e interfaz visual web (`visor_encoders.html`) vía WebSerial API.

---

## 9. Bitácora de Validación Experimental del Sensor de Gases MiCS-5524 y Filtrado Digital (Semana 9)

### 9.1 Configuración de Hardware y Asignación de Pines (ESP32-S3 N16R8)
Para mitigar el consumo excesivo de corriente y masa de los sensores cerámicos tradicionales (MQ-9), se validó el microsensor MEMS semiconductor **MiCS-5524** (SGX Sensortech) montado sobre placa de desarrollo **ESP32-S3-DevKitC-1** (Módulo Sparkle IoT XH-S3E, 16 MB Flash, 8 MB Octal PSRAM):

| Señal del Sensor | Pin Conectado | Configuración / Justificación Eléctrica |
| :--- | :--- | :--- |
| **VCC** | **Pin 5V** (DevKit V1 externo) | Suministro de 5.0 V estables para el micro-calefactor MEMS ($\sim 32\text{ mA}$, $\sim 160\text{ mW}$). |
| **GND** | **GND común** (Puente físico) | **CRÍTICO:** Tierra compartida obligatoria entre la fuente de 5V y el ESP32-S3 para cerrar el lazo del ADC. |
| **OUT / A0** | **GPIO 4 (ADC1_CH3)** | Entrada analógica con atenuación de 11 dB ($0 - 3.14\text{ V}$ fondo de escala). Inmune a cortes por Wi-Fi. |
| **EN (Enable)** | **DESCONECTADO** o **GPIO 5** | Pin **Active-LOW** (resistencia pull-down interna mantiene el calefactor encendido al dejarlo al aire). |

### 9.2 Hallazgos Experimentales y Solución de Problemas
1. **Lógica Active-LOW del Pin `EN`:**
   - La placa breakout integra un transistor inversor con resistencia pull-down.
   - Poner `EN = HIGH` (o a 5V/3.3V) fuerza el apagado del calefactor.
   - Poner `EN = LOW` o dejarlo desconectado (al aire) activa el calefactor permanentemente, alcanzando $\sim 300^\circ\text{C}$ de catálisis en la membrana de $\text{SnO}_2$ (cápsula templada al tacto).
2. **Falla por Falta de Tierra Común (GND Flotante):**
   - Síntoma: Señal analógica saturada en el límite digital del ADC ($3.142\text{ V}$) con ruido impulsivo masivo hacia valles de $2.5\text{V}$, sin presencia de analito.
   - Diagnóstico: Entrada analógica de alta impedancia actuando como antena de ruido electrostático al no existir referencia común entre el ESP32 de potencia y el ESP32-S3 de procesamiento.
   - Solución: Se colocó el jumper de tierra común entre ambas placas, estabilizando de inmediato la línea base en aire limpio a $V_{\text{clean}} \approx 0.5\text{V} - 0.6\text{V}$.
3. **Respuesta Transitoria a Impulso y Exposición Prolongada:**
   - En aire limpio: $V_{\text{clean}} \approx 0.55\text{ V}$, $R_s > 100\text{ k}\Omega$, Ratio $R_s/R_0 \approx 1.000$.
   - Ante vapor de etanol: El voltaje se eleva a $2.5\text{V} - 2.8\text{V}$ y $R_s$ cae a $\approx 550\,\Omega$ ($Ratio \approx 0.055$, detección al 100%).
4. **Validación Comparativa de Filtros Digitales y Telemetría Wi-Fi Inalámbrica:**
   - **Enlace Wi-Fi SoftAP Autónomo (Arquitectura Primario-Secundario):**
     - El ESP32-S3 actúa como SoftAP (`ESP32-GasSensor`, IP `192.168.4.1`) exponiendo endpoints JSON `/data` y `/calibrate` a 10–12 Hz.
     - Esta arquitectura inalámbrica desacoplada valida experimentalmente la recepción continua de telemetría hacia la **Raspberry Pi 5** (Unidad Central del hexápodo primario) o PC de supervisión sin cables.
   - **Señal Cruda (*Raw*):** Ruidosa, con oscilaciones continuas por conmutación y turbulencia térmica ambiental.
   - **Filtro de Mediana ($N=5$):** Elimina ruidos atípicos y picos espurios preservando el 97% de la amplitud de pico con un retardo insignificante ($\approx 200\text{ ms} \equiv < 2\text{ cm}$ de error espacial a $8\text{ cm/s}$). **Óptimo para mapeo continuo en marcha.**
   - **Filtro Exponencial EMA ($\alpha=0.20$):**
     * *Por qué se implementa en el MiCS-5524:* Funciona como un filtro pasa-bajos IIR de primer orden ($y[k] = \alpha x[k] + (1-\alpha)y[k-1]$) en cascada tras la mediana ($N=5$). A $f_s = 20\text{ Hz}$ ($T_s = 0.05\text{ s}$), $\alpha = 0.20$ da una constante de tiempo $\tau \approx T_s\frac{1-\alpha}{\alpha} = 0.20\text{ s}$ ($f_c \approx 0.7\text{ Hz}$, $t_{90} \approx 0.46\text{ s}$), mucho menor al tiempo de respuesta química del MiCS-5524 ($t_{90} \sim 1\text{--}2\text{ s}$). Esto suaviza el ruido térmico por convección y reduce la variabilidad muestra a muestra en $>80\%$ sin distorsionar la pluma real de gas, evitando que la ley potencial de Wolkenstein amplifique oscilaciones hacia el mapa de calor en ROS 2, con consumo mínimo de memoria $O(1)$. **Óptimo para régimen *Stop-and-Measure* y estabilización de ppm.**
     * *Aplicabilidad a otros sensores de gas (ej. MQ-9 del robot primario):* Sí es recomendable aplicarlo a cualquier sensor MOS en régimen térmico continuo (como el MQ-9 a 5V), ya que el *oversampling* en ráfaga (20 muestras en $\sim 1.6\text{ ms}$) solo elimina ruido ADC instantáneo, pero no turbulencias de aire entre periodos de $50\text{ ms}$. Al ser el MQ-9 cerámico más lento que el MiCS-5524 MEMS, admite $\alpha \in [0.15, 0.20]$ a $20\text{ Hz}$ sin pérdida de dinámica real. (Única excepción: en sensores con ciclado térmico alternado 1.5V/5V, solo debe aplicarse dentro de cada fase estable).
5. **Fundamentación Teórica del Modelo de Sensado, Ecuación de Wolkenstein y Transducción a ppm:**
   - **Proporción de Gas Ascendente ($\mathbf{R_0 / R_s}$):** Físicamente, el óxido de estaño ($\text{SnO}_2$) reduce su resistencia ante gases reductores. Para la interfaz del operador y telemetría de monitoreo, se estableció la proporción ascendente $\frac{R_0}{R_s}$ (arranca en $1.000$ en aire limpio y asciende a $>1.5 - 10.0$ ante presencia de gas) y el porcentaje de intensidad $I_{gas} = (1 - R_s/R_0) \times 100\%$.
   - **Extracción de Coordenadas de la Curva de Sensibilidad del Datasheet (SGX DS-0098):**
     En la gráfica log-log de *Sensitivity Characteristics* del MiCS-5524, el eje de ordenadas muestra $\frac{R_s}{R_0}$ ($0.05$ a $1.0$) y la abscisa muestra la concentración $C$ en ppm ($1$ a $1000\text{ ppm}$). Para Monóxido de Carbono ($\text{CO}$):
     * $C = 1\text{ ppm} \implies R_s/R_0 \approx 0.88$
     * $C = 10\text{ ppm} \implies R_s/R_0 \approx 0.52$
     * $C = 25\text{ ppm}$ (Límite permisible TLV-TWA según D.S. 024-2016-EM) $\implies R_s/R_0 \approx 0.40$
     * $C = 100\text{ ppm}$ $\implies R_s/R_0 \approx 0.24$
     * $C = 1000\text{ ppm}$ $\implies R_s/R_0 \approx 0.09$
   - **Propósito y Justificación de la Ecuación de Wolkenstein-Clifford:**
     1. *Sustento Físico-Químico:* En semiconductores MOS, los electrones liberados por la desorción reactiva del oxígeno superficial siguen la cinética de Wolkenstein: $\frac{R_s}{R_0} = A \cdot C^{-B}$. No es un ajuste empírico arbitrario, sino un modelo termodinámico de estado sólido.
     2. *Linealización Logarítmica:* $\ln(R_s/R_0) = \ln(A) - B \cdot \ln(C)$. Mediante regresión sobre los puntos del datasheet para $\text{CO}$, se determinan los coeficientes canónicos: $A \approx 0.88$ y pendiente $B \approx 0.35$.
     3. *Inferencia en Tiempo Real en Firmware:* Permite al ESP32 y a ROS 2 calcular $C$ analíticamente en una sola instrucción sin agotar RAM en tablas de búsqueda (*lookup tables*).
   - **Deducción Matemática Completa: De Voltaje $V_{out}$ a Concentración $C(\text{ppm})$:**
     1. Divisor de tensión del módulo hardware ($V_{CC} = 5.0\text{ V}$, $R_L = 820\,\Omega$):
        $$V_{out} = V_{CC} \cdot \frac{R_L}{R_s + R_L} \implies R_s = R_L \cdot \left(\frac{V_{CC} - V_{out}}{V_{out}}\right)$$
     2. Normalización frente a la línea base en aire limpio ($R_0$):
        $$\frac{R_s}{R_0} = \frac{R_L}{R_0} \cdot \left(\frac{V_{CC} - V_{out}}{V_{out}}\right)$$
     3. Igualación con la ley de potencias de Wolkenstein:
        $$A \cdot C^{-B} = \frac{R_L}{R_0} \cdot \left(\frac{V_{CC} - V_{out}}{V_{out}}\right) \implies C^{-B} = \frac{1}{A} \cdot \frac{R_L}{R_0} \cdot \left(\frac{V_{CC} - V_{out}}{V_{out}}\right)$$
     4. Despeje explícito de la concentración $C$:
        $$\mathbf{C(\text{ppm}) = \left[ A \cdot \frac{R_0}{R_L} \cdot \left( \frac{V_{out}}{V_{CC} - V_{out}} \right) \right]^{\frac{1}{B}}}$$
   - **Tabla de Correspondencia Metrológica ($R_0 = 4000\,\Omega$, $R_L = 820\,\Omega$, $V_{CC} = 5.0\text{ V}$):**
     * Aire Limpio (Fondo): $V_{out} \approx 0.85\text{ V} \implies R_s/R_0 = 1.00 \implies C \approx 0.7\text{ ppm}$ (Condición segura).
     * Límite Permisible (TLV-TWA D.S. 024-2016-EM): $V_{out} \approx 1.68\text{ V} \implies R_s/R_0 \approx 0.40 \implies C = 25.0\text{ ppm}$ (Alerta amarilla).
     * Atmósfera Crítica (Peligro Inmediato): $V_{out} \approx 2.32\text{ V} \implies R_s/R_0 \approx 0.24 \implies C = 100.0\text{ ppm}$ (Evacuación obligatoria).
     * Techo del ADC ($3.14\text{ V}$): Saturación eléctrica ($C > 450\text{ ppm}$).
   - **Respaldo Académico para la Calibración de $R_0$ en Aire Limpio:**
     - *SGX Sensortech (Datasheet DS-0098 / AAN-004):* Dispersión de fabricación en $R_0$ de $100\text{ k}\Omega$ a $1500\text{ k}\Omega$ (un orden de magnitud), exigiendo calibración de línea base en campo.
     - *Bârsan & Weimar (2001, Journal of Electroceramics):* Demuestran que el único invariante físico frente a variaciones granulométricas de la película es el ratio normalizado $R_s/R_0$.
     - *Burgués & Marco (2018, Sensors and Actuators B):* Justifican que en robótica móvil de exploración la calibración diferencial al inicio de la misión en zona ventilada (*zero-gas reference*) elimina el error sistemático por temperatura y tolerancias.
   - **Valor de Calibración Experimental Guardado en NVS (ESP32-S3, Laboratorio 26/11/2026):**
     * Resistencia basal medida en aire limpio: **$R_0 = 2496.4\,\Omega$** ($2.50\text{ k}\Omega$), equivalente a $V_{\text{clean}} \approx 1.24\text{ V}$ con $V_{CC} = 5.0\text{ V}$ y $R_L = 820\,\Omega$. Almacenado en la memoria no volátil (NVS) del ESP32-S3 (`Preferences.h`).
     * **Zona Muerta (*Deadband* $3\sigma$):** Se aplica un umbral de banda muerta del $8\%$ alrededor de $R_0$ ($R_s/R_0 \ge 0.92 \implies 0.0\text{ ppm}$ y $0\%$) para suprimir micro-fluctuaciones térmicas y de cuantización del ADC ($\pm 4\%\text{--}5\%$ pico a pico, $\sigma_{\text{basal}} \approx 2\%\text{--}2.5\%$). Respaldo académico: criterio $3\sigma$ de Límite de Detección (LOD) de **IUPAC (Currie, 1995, *Pure and Applied Chemistry*)** y su aplicación a sensores MOX por **Burgués, Jiménez-Soto & Marco (2018, *Analytica Chimica Acta*, 1013)**.
   - **Ensayos con Analitos Reales:** Validación comprobada ante vapores de Etanol y Monóxido de Carbono ($\text{CO}$) por combustión incompleta (ascua/brasa de fósforo en micro-cámara controlada con ventilación cruzada).
6. **Condición de Saturación Práctica:**
   - Saturación química: Por encima de $500\text{ ppm}$ en etanol y $1000\text{ ppm}$ en $\text{CO}$ según datasheet SGX DS-0098.
   - Saturación eléctrica: Con $V_{CC}=5\text{V}$ y $R_L=820\,\Omega$, cuando $R_s \le 485\,\Omega$, $V_{OUT} \ge 3.14\text{ V}$, alcanzando el fondo de escala del ADC del ESP32-S3.
7. **Justificación Metrológica de No Requerir Calibración Absoluta con Sensor Patrón:**
   Ante la consulta del jurado evaluador sobre la fidelidad de las mediciones del MiCS-5524 sin contar con un detector patrón continuo de laboratorio, se establecen 5 fundamentos técnicos y académicos:
   - **1. Alcance Operativo de Detección Temprana (*Screening / Safety Thresholds* vs. Laboratorio Químico):** El objetivo del robot secundario de mínima envolvente (<650 g) es la inspección remota sin ingreso (*no-entry*). Su tarea no es certificar la composición química al 0.01%, sino clasificar la atmósfera en zonas discretas de seguridad bajo el D.S. N° 024-2016-EM: Zona Segura (<25 ppm CO), Alerta (25-50 ppm CO) y Evacuación Inmediata (>100 ppm CO). Los saltos de voltaje del sensor ($0.8\text{ V} \to 2.5\text{ V} \to 3.14\text{ V}$) son 100% resolutivos para activar las alarmas y maniobras evasivas en ROS 2.
   - **2. Invariante Físico de Conductividad Relativa ($R_s / R_0$):** Bârsan & Weimar (2001, *Journal of Electroceramics*) demuestran que las tolerancias de fabricación en películas de $\text{SnO}_2$ hacen inútil buscar resistencias absolutas fijas, pero el ratio normalizado $R_s / R_0$ es un parámetro invariante del material semiconductor.
   - **3. Zero-Gas Reference Tracking en Robótica Móvil:** Burgués & Marco (2018, *Sensors and Actuators B*) establecen que en robótica móvil de exploración ambiental el método metrológico óptimo es calibrar la línea base $R_0$ dinámicamente en zona segura/ventilada al arrancar la misión. Esto cancela el error sistemático de cero (*offset drift*) y las variaciones por temperatura ambiental sin requerir sensores adicionales.
   - **4. Trazabilidad Heredada del Fabricante (SGX Sensortech DS-0098):** Al acoplar el divisor resistivo ($R_L = 820\,\Omega$) con las constantes teóricas $A$ y $B$ del fabricante, el cálculo de concentraciones hereda la calibración de cámara estandarizada del fabricante de semiconductores.
   - **5. Repetibilidad Experimental Comprobada:** En los ensayos de laboratorio (registrados en los CSVs de misión), el sensor demostró ausencia de histéresis: tras picos de saturación, desorbió el gas y retornó con exactitud a su línea base ($V_{base} \approx 0.85\text{ V}$, proporción $R_0 / R_s \approx 1.000$) con un tiempo de respuesta dinámico ultra-rápido ($t_{90} < 2\text{ s}$).
8. **Ecosistema de Software y Documentación:**
   - Firmware dual (Wi-Fi SoftAP + Serial JSON + NVS + `ppm_etanol`/`ppm_co`): `pruebas/sensor_gas/firmware_mics5524/firmware_mics5524.ino`.
   - Firmware Solo-Serial Anti-Brownout (ESP32-S3 MAC `20:6e:f1:99:90:0c` en `COM12`, sin radio Wi-Fi): `pruebas/sensor_gas/firmware_mics5524_serial/firmware_mics5524_serial.ino` (NVS `R0 = 2235.2` $\Omega$ tras recalibración del 27/11/2026).
   - Firmware de respaldo en Arduino Nano (`COM15`, ADC 0–5V, EEPROM): `pruebas/sensor_gas/firmware_mics5524_nano/firmware_mics5524_nano.ino` + `iniciar_visor_mics_nano.bat`.
   - Visor OpenCV en Python (Serial y Wi-Fi): [`visor_gas_python.py`](file:///c:/Users/ASUS/OneDrive/Escritorio/Todo/Propio/Agentes_Antigravity/RedaccionTesis/pruebas/sensor_gas/visor_gas_python.py).
   - Limpiador y Graficador estilo MATLAB (recorta línea plana inicial/final con 15 s de margen previo, sin duplicar `*_limpio.csv`): [`graficar_csv_gas_recortado.py`](file:///c:/Users/ASUS/OneDrive/Escritorio/Todo/Propio/Agentes_Antigravity/RedaccionTesis/pruebas/sensor_gas/graficar_csv_gas_recortado.py) + `graficar_datos_gas_limpio.bat`.
   - Comparador múltiple de curvas EMA estilo MATLAB: [`comparar_csv_ema.py`](file:///c:/Users/ASUS/OneDrive/Escritorio/Todo/Propio/Agentes_Antigravity/RedaccionTesis/pruebas/sensor_gas/comparar_csv_ema.py) + `comparar_datos_gas_ema.bat`.
   - Lanzadores ejecutables: [`iniciar_visor_gas_serial.bat`](file:///c:/Users/ASUS/OneDrive/Escritorio/Todo/Propio/Agentes_Antigravity/RedaccionTesis/iniciar_visor_gas_serial.bat) (`COM12`) e [`iniciar_visor_gas_wifi.bat`](file:///c:/Users/ASUS/OneDrive/Escritorio/Todo/Propio/Agentes_Antigravity/RedaccionTesis/iniciar_visor_gas_wifi.bat).
   - Interfaz web interactiva con WebSerial API: `pruebas/sensor_gas/visor_gas_mics5524.html`.
   - Procedimiento de ensayo de saturación por microinyección volumétrica registrado en Notion (`Universidad / 2026-2 / Tesis 2 / Avances / Sensor de gases`).
9. **Respaldo DSP, Diferencias MQ-9 vs. MiCS-5524 y Protocolo de Pruebas (26–28/11/2026):**
   - **Citas DSP agregadas a Overleaf (`capitulo3NEW1.tex` + `referencias_clean.bib`):** *Gallagher & Wise (1981, IEEE TASSP)* para mediana móvil ($N=5$) y *Oppenheim & Schafer (2010)* + *Burgués et al. (2020)* para el filtro IIR EMA ($\alpha = 0.20$, complejidad $O(1)$, $\tau \ll t_{90}$).
   - **Diferencias esperadas entre MQ-9 y MiCS-5524 aún calibrados en el mismo aire limpio:** La calibración unipuntual iguala únicamente el punto de partida ($R_0$), pero ambos difieren en parámetros de Wolkenstein ($A, B$), velocidad de respuesta ($t_{90} < 2\text{ s}$ MEMS vs. cerámico más lento), selectividad cruzada y hardware ADC ($R_L = 820\,\Omega$ en $3.14\text{ V}$ vs. $10\text{ k}\Omega$ en $5\text{ V}$). Se validan mediante correlación temporal ($r > 0.90$) y coincidencia en umbrales normativos (D.S. N° 024-2016-EM).
   - **Pruebas experimentales realizadas/planificadas:** Estabilidad basal y persistencia NVS; gradiente espacial por distancia en etanol ($5\text{ cm}$, $10\text{ cm}$, $15\text{ cm}$ — observando mayor tiempo de saturación en $3.14\text{ V}$ a $5\text{ cm}$ y rápida recuperación a $15\text{ cm}$); exposición controlada a $\text{CO}$; intercalibración simultánea co-localizada MQ-9/MiCS-5524; y telemetría UDP (`puerto 5005`) hacia Raspberry Pi 5.

---

## 10. Bitácora de Validación Experimental del Subsistema de Visión UVC (ESP32-S3 + Cámara Mini USB Type-C)

### 10.1 Requerimientos Eléctricos y Modo Host USB (VBUS 5V)
Para dotar al hexápodo secundario de inspección visual en galerías mineras estrechas, se integró una cámara mini USB Type-C (sensor CMOS 1 MP, compresión de hardware MJPEG integrada) controlada directamente por el ESP32-S3 a través de su periférico Host USB nativo:
- **Alimentación Forzada de VBUS:** El microcontrolador ESP32-S3 DevKitC cuenta con un diodo Schottky de aislamiento que impide energizar el conector USB hacia afuera. La cámara requiere alimentación externa de 5.0 V inyectada forzosamente a su línea VBUS para energizar el procesador de compresión DSP y sensor óptico.
- **Disipación Térmica:** La micro-cámara concentra $\sim 0.75\text{ W}$ en un área reducida ($2.5\text{ cm}^2$), estabilizándose en régimen estacionario entre $50^\circ\text{C}$ y $60^\circ\text{C}$ (comportamiento térmico admisible para silicio DSP sin disipador pasivo).

### 10.2 Comparativa Experimental: Transmisión Serial vs Wi-Fi SoftAP
1. **Transmisión Serial (UART0 a 1.5 MBaud):**
   - **Protocolo de Trama Binaria:** Encabezado de 16 bytes con sincronismo `0xFFAA55FF`, longitud, resolución y CRC.
   - **Rendimiento:** **8.7 FPS estables a $480 \times 320$ MJPEG** ($\approx 14.9\text{ KB/frame}$, ancho de banda $\approx 130\text{ KB/s}$).
   - **Lección Aprendida (Desacoplamiento de Tareas):** En la versión preliminar V1, el envío bloqueante por UART dentro del callback USB congelaba las transferencias URB. Se desacopló en la V2 mediante doble buffer en Octal PSRAM (`MALLOC_CAP_SPIRAM`) y descarte no bloqueante de cuadros.
2. **Transmisión Inalámbrica Wi-Fi (Modo SoftAP 2.4 GHz):**
   - **Configuración de Red:** SoftAP $802.11\text{ b/g/n}$ (SSID `ESP32S3-CAM`, IP `192.168.4.1`).
   - **Protocolo:** Servidor HTTP en puerto 80 con endpoint MJPEG multipart `/stream` (`multipart/x-mixed-replace;boundary=frame`).
   - **Rendimiento:** Fluidez continua ($15\text{ FPS}$ a $480 \times 320$) y ancho de banda holgado ($> 1.5\text{ MB/s}$ frente a $\approx 0.25\text{ MB/s}$ requeridos), con latencia promedio de $\approx 1.0\text{ s}$ por buffering TCP en el cliente receptor, óptima para monitoreo de seguridad.

---

## 11. Bitácora de Validación Experimental del Subsistema Integrado: Cámara UVC + Sensor de Gases MiCS-5524 Simultáneos (ESP32-S3 Wi-Fi)

Esta sección consolida la operación concurrente en tiempo real de los subsistemas visual y ambiental sobre un único procesador ESP32-S3 (N16R8):

### 11.1 Arquitectura Concurrente Multihilo y Asignación por Núcleos (FreeRTOS)
Para garantizar cero interferencias entre la adquisición de datos de seguridad y la compresión/transmisión de video, se implementó una estricta segregación por núcleos de hardware:
- **Núcleo 0 (Core 0 - Control Ambiental y Servicios de Red):**
  - Muestreo analógico del MiCS-5524 a 20 Hz en **GPIO 4** (`ADC1_CH3`, completamente compatible e independiente del transceptor Wi-Fi).
  - Filtrado digital dual: Mediana ($N=5$) para eliminación de espurios y filtro exponencial EMA ($\alpha=0.20$) para estabilidad de línea base.
  - Pila TCP/IP LwIP y servidor HTTP multipart multiconexión en puerto 80 (`/stream`, `/data`, `/gas`, `/calibrate`, `/`).
- **Núcleo 1 (Core 1 - Percepción Visual y Host USB UVC):**
  - Driver UVC Host nativo conectado a pines USB D+/D-.
  - Desempaquetado MJPEG continuo en Octal PSRAM de 8 MB con buffer de cuadros de 512 KB (`MALLOC_CAP_SPIRAM`).
  - Tarea de streaming a 15 FPS en resolución $480 \times 320$.

### 11.2 Mecanismo de Tolerancia a Desconexión en Caliente (*Hot-Plug / Hot-Unplug Robustness*)
1. **Problema Detectado en Pruebas Físicas:**
   - Si la cámara no estaba conectada al energizar el sistema o si se desconectaba durante la marcha, el manejador HTTP entraba en espera pasiva sin despachar bytes al socket TCP.
   - El cliente (Python/Navegador) sufría *timeout* a los 3.5 s, cerraba el socket en su extremo y dejaba el semáforo `s_stream_client` del ESP32 bloqueado permanentemente (`503 Service Unavailable`).
2. **Solución Implementada: *Standby Frame* Dinámico:**
   - Se diseñó un cuadro JPEG estándar de reserva (standby frame de 16x16 px, 631 bytes) transmitido a 2 Hz cuando la cámara no está conectada o está inicializando.
   - **Beneficios Comprobados:**
     - El cliente recibe confirmación inmediata `HTTP 200 OK` sin desbordar el socket.
     - Si el visor se cierra, `httpd_resp_send_chunk` detecta el cierre del socket al instante y libera el semáforo `s_stream_client`.
     - **El sensor de gases y su osciloscopio en tiempo real continúan operando al 100 % en el Núcleo 0 sin alteración.**
     - Apenas el usuario conecta la cámara física al puerto USB, el Núcleo 1 levanta la negociación UVC y el stream conmuta al video real sin requerir reinicio del ESP32 ni del software de monitoreo.

### 11.3 Ecosistema de Software y Carpeta Dedicada (`pruebas/integradas_camara_gas/`)
Todos los recursos desarrollados para esta etapa se encuentran centralizados en el espacio de trabajo:
- **Firmware C (ESP-IDF v5.4.4):** [`pruebas/integradas_camara_gas/firmware_camara_gas/main_v4_camara_gas.c`](file:///c:/Users/ASUS/OneDrive/Escritorio/Todo/Propio/Agentes_Antigravity/RedaccionTesis/pruebas/integradas_camara_gas/firmware_camara_gas/main_v4_camara_gas.c).
- **Visor Unificado OpenCV en Python:** [`pruebas/integradas_camara_gas/visor_integrado_python.py`](file:///c:/Users/ASUS/OneDrive/Escritorio/Todo/Propio/Agentes_Antigravity/RedaccionTesis/pruebas/integradas_camara_gas/visor_integrado_python.py):
  - Panel izquierdo (640x480): Video UVC en vivo a 15 FPS con telemetría superpuesta (resolución, framerate, KB/s, contador de tramas) y conmutación visual a recuadro de espera informativo si la cámara está desconectada.
  - Panel derecho (430 px): Barra de nivel de gas con código de alerta cromático (Verde <15%, Amarillo >15%, Naranja >40%, Rojo >70%), voltajes EMA/Mediana/Raw, resistencias $R_s$ y $R_0$, ratio adimensional $R_0/R_s$ y osciloscopio de voltaje dinámico de 120 muestras.
  - Funciones interactivas por teclado: Calibración remota de $R_0$ (`C`), captura fotográfica combinada (`S`) y exportación masiva de telemetría a formato CSV (`E`).
- **Lanzador de un Clic (.bat):** [`pruebas/integradas_camara_gas/iniciar_visor_integrado.bat`](file:///c:/Users/ASUS/OneDrive/Escritorio/Todo/Propio/Agentes_Antigravity/RedaccionTesis/pruebas/integradas_camara_gas/iniciar_visor_integrado.bat).

### 11.4 Despliegue en Hexápodo Primario (Raspberry Pi 5 - Ubuntu 22.04 LTS Headless) y Módulo Estandarizado (`pruebas_para_raspberry/`)
Para la operación autónoma dentro de la arquitectura cooperativa multirrobot, todos los entregables de enlace se encuentran organizados y versionados en `pruebas/integradas_camara_gas/pruebas_para_raspberry/`:
- **`V1_firmware_esp32_camara_gas.c`:** Firmware definitivo del ESP32-S3 (Secundario). Servidor TCP puerto 81 (`/stream`), emisor UDP de gas a 20 Hz en puerto 5005 y soporte Hot-Plug.
- **`V1_nodo_raspberry_headless.py`:** Nodo de supervisión y caja negra para Raspberry Pi 5 **sin monitor**.
  - Operación continua sin interfaz gráfica: elimina el consumo de GPU/X11 y corre nativamente sobre Ubuntu 22.04 LTS.
  - Registro auditable continuo en caja negra CSV (`registro_mision_hexapodo.csv`) a 5 Hz.
  - Clasificación de seguridad según D.S. N° 024-2016-EM (Aire limpio, Detección moderada, Alta toxicidad, Evacuación crítica).
  - Integración híbrida con **ROS 2 Humble**: publica automáticamente en los tópicos `/secondary_robot/camera/compressed` y `/secondary_robot/gas_telemetry` si `rclpy` está disponible, o funciona en modo autónomo si no se usa ROS.
  - Telemetría en tiempo real formateada en consola SSH mediante secuencias ANSI.
- **`ejecutar_en_raspberry.sh`:** Script ejecutable de lanzamiento para Linux en Raspberry Pi 5.
- **`V1_visor_laptop_con_pantalla.py` y `iniciar_visor_laptop.bat`:** Herramientas para estación de control en laptop con pantalla gráfica.

### 11.5 Segunda Versión Maestra: Control de Iluminación de Inspección por Hardware RMT (V2)
Para responder a los requerimientos de inspección visual en galerías y ductos mineros en penumbra absoluta, se desarrolló e integró la **Segunda Versión Maestra (V2)** del subsistema sensorial:

1. **Firmware Maestro V2 (`V2_firmware_esp32_camara_gas_luz.c` / `main_v8_camara_gas_luz.c`):**
   - **Actuador:** LED RGB inteligente direccionable WS2812/SK6812 integrado en la tarjeta Sparkle IoT N16R8 en **GPIO 48**.
   - **Driver Dedicado de Hardware RMT:** Implementado mediante el periférico nativo **RMT (Remote Control Transceiver)** a $10\text{ MHz}$ ($100\text{ ns}$ de resolución temporal fija por tick).
     - Bit `'0'`: Pulso en alto de $300\text{ ns}$ (3 ticks) y bajo de $900\text{ ns}$ (9 ticks).
     - Bit `'1'`: Pulso en alto de $900\text{ ns}$ (9 ticks) y bajo de $300\text{ ns}$ (3 ticks).
     - Reset Latch: Nivel bajo de $500\,\mu\text{s}$ (5000 ticks) garantizando extinción total.
     - **Inmunidad Total a Jitter:** La transmisión se ejecuta por hardware DMA sin depender de la CPU ni sufrir demoras por fallos de memoria caché en Flash, eliminando el encendido espurio en verde.
   - **Canales de Control Remoto:**
     - Endpoint HTTP en puerto 80: `GET /light?state=1` (encender), `GET /light?state=0` (apagar), `GET /light?state=toggle` (alternar).
     - Dashboard Web integrado en `http://192.168.4.1/` con botón interactivo.
     - Estado por defecto al encendido: **Apagada ($0\text{ lux}$)**. Al activarse: **Blanco puro al 100% ($R=255, G=255, B=255, W=255$)**.

2. **Visualizador de Estación Terrena V2 (`V2_visor_laptop_con_luz.py` / `visor_integrado_con_luz.py`):**
   - Incorpora control interactivo de luz en caliente mediante la pulsación de la tecla **`[L]`**.
   - HUD táctico con indicación en tiempo real: badge `[ LUZ: ENCENDIDA ] (100% Blanco)` en amarillo brillante o `[ LUZ: APAGADA ]` en gris, más indicador de estado en la barra superior.
   - Lanzador rápido de un clic: [`iniciar_visor_con_luz.bat`](file:///c:/Users/ASUS/OneDrive/Escritorio/Todo/Propio/Agentes_Antigravity/RedaccionTesis/pruebas/integradas_camara_gas/iniciar_visor_con_luz.bat).

3. **Nodo Supervisor para Hexápodo Primario V2 (`V2_nodo_raspberry_headless_con_luz.py`):**
   - Opera en Raspberry Pi 5 (Ubuntu 22.04 LTS) en modo headless.
   - Incluye cliente HTTP asíncrono para encender/apagar la luz del robot secundario a distancia.
   - Habilita la suscripción al tópico ROS 2 `/hexapodo/cmd_luz` (`std_msgs/msg/Bool`), permitiendo a los algoritmos de navegación y exploración autónoma activar la iluminación al detectar zonas de baja visibilidad.

---

## 12. Validación Experimental del Enlace Inalámbrico Cooperativo en Modo Estación (STA) y Actuadores (Semana 13)

Esta sección documenta la validación del enlace inalámbrico de campo donde el robot secundario opera como nodo cliente (Modo Estación - STA) conectado a la red local autónoma generada por el robot primario (Raspberry Pi 5 Hotspot), garantizando la total independencia de infraestructuras externas.

### 12.1 Configuración de Red Host en Robot Primario (Raspberry Pi 5)
- **SSID del Hotspot:** `aleskypi-5`
- **Contraseña:** `alesky69` (WPA2-Personal, CCMP, Canal 6 en 2.4 GHz)
- **IP del Gateway (Robot Primario):** `10.42.0.1`
- **Subred asignada por DHCP:** `10.42.0.0/24`
- **Configuración de Persistencia en NetworkManager (`nmcli`):**
  Para evitar que la Raspberry Pi desactive el modo Access Point al detectar redes Wi-Fi institucionales o al reiniciar, se fijó el perfil con máxima prioridad:
  ```bash
  sudo nmcli connection modify Hotspot connection.autoconnect yes
  sudo nmcli connection modify Hotspot connection.autoconnect-priority 100
  sudo nmcli connection modify Hotspot connection.id aleskypi-5
  ```

### 12.2 Estación de Control Laptop con Doble Interfaz Wi-Fi (Enrutamiento Simultáneo)
Para permitir el monitoreo en tiempo real del robot sin perder conexión a Internet en la computadora del operador, se integró el adaptador USB Wi-Fi **TP-Link TL-WN725N** (Realtek RTL8188EU, $802.11\text{n}$):
- **Interfaz 1 (`Wi-Fi` - Intel Wi-Fi 6 AX101):** Conectada a la red de internet institucional (`UTEC-Alumnos`, canal 5 GHz). Métrica de gateway predeterminada activa para tráfico WAN global.
- **Interfaz 2 (`Wi-Fi 2` - TP-Link RTL8188EU):** Conectada exclusivamente al Hotspot `aleskypi-5` (`10.42.0.178`).
- **Rendimiento Medido:** Latencia hacia la Raspberry Pi 5 (`10.42.0.1`) de **$6\text{ ms}$**, y latencia hacia Internet de **$34\text{ ms}$** operando de forma simultánea e ininterrumpida.

### 12.3 Procedimiento de Acceso y Control Remoto a la Raspberry Pi 5 por Terminal (SSH sobre Wi-Fi)
Para operar el robot primario o ejecutar scripts de monitoreo sin cables ni pantallas externas:

1. **Credenciales y Parámetros de Enlace:**
   - **Red Wi-Fi (Hotspot del RPi):** `aleskypi-5` (Contraseña de Wi-Fi: **`alesky69`**).
   - **IP de la Raspberry Pi 5:** `10.42.0.1` (o resolución mDNS `aleskypi-5.local`).
   - **Puerto:** `22` (SSH estándar).
   - **Usuario SSH:** `alesky`
   - **Contraseña de usuario SSH / Sudo:** **`alesky`** *(sin el 69)*.

2. **Comando de Conexión (desde PowerShell en Windows o Terminal en Linux/Mac):**
   ```powershell
   ssh alesky@10.42.0.1
   ```
   *(Alternativa mDNS si la IP no está a mano: `ssh alesky@aleskypi-5.local`).*

3. **Transferencia Rápida de Archivos desde la Laptop a la Pi (`scp`):**
   ```powershell
   # Enviar un script a la carpeta home del Raspberry Pi:
   scp ruta/del/archivo.py alesky@10.42.0.1:~/

   # Descargar datos o logs de la Pi a la laptop:
   scp alesky@10.42.0.1:~/registro_mision_hexapodo.csv ./
   ```

4. **Comandos Críticos de Operación en Sesión Remota:**
   - **Lanzar Monitor TUI de Telemetría (Cámara + Gas + Luz):**
     ```bash
     python3 monitor_hexapodo.py
     ```
   - **Verificar Estado de Red y Clientes Conectados:**
     ```bash
     nmcli device status
     arp -a
     ```
   - **Reactivar Hotspot si fue desactivado manualmente:**
     ```bash
     sudo nmcli connection up aleskypi-5
     ```

### 12.4 Firmwares Validados y Estandarizados (Repositorio GitHub)
1. **Firmware Integral Maestro (`VALIDADO_EXITOSO_firmware_esp32s3_sta_camara_gas_luz.c`):**
   - Framework: **ESP-IDF v5.4.4** nativo en C con FreeRTOS multicore.
   - **Navegación y Autonomía:** Conexión automática en modo STA a `aleskypi-5` con bucle de reconexión persistente infinito. Asignación IP fija/dinámica `10.42.0.53`.
   - **Visión UVC (Core 1):** Driver UVC Host nativo negociando MJPEG $480 \times 320$ px a **$14.9\text{ FPS}$ y $\approx 220\text{ KB/s}$ estables** en puerto 81 TCP (`/stream`). Mecanismo de cuadro de espera (*Standby Frame*) de 16x16 px a 2 Hz ante desconexión física de la cámara (*Hot-Plug* tolerante).
   - **Telemetría de Gas (Core 0):** Muestreo analógico ADC1 CH3 (GPIO 4) del MiCS-5524 a 20 Hz con calibración por eFuses, filtro de mediana ($N=5$) y filtro exponencial EMA ($\alpha=0.20$). Emisión continua de datagramas UDP JSON hacia `10.42.0.1:5005`.
   - **Actuador de Luz de Inspección:** LED direccionable WS2812 en **GPIO 48** modulado mediante periférico hardware **RMT** a 10 MHz. Conmutación en caliente mediante `GET /light?state=1` o `state=toggle` en puerto 80 HTTP.
   - **Calibración Remota de $R_0$:** Endpoint `/calibrate` para fijar el auto-cero en aire limpio.
2. **Firmware Ligero de Gas Arduino (`firmware_arduino_solo_gas_sta_rpi.ino`):**
   - Diseñado para pruebas rápidas de laboratorio o ensayos ambientales donde no se requiera la cámara UVC. Conexión STA a `aleskypi-5` y emisión UDP a 20 Hz hacia `10.42.0.1:5005`.
3. **Monitor TUI para Raspberry Pi 5 (`monitor_hexapodo.py`):**
   - Interfaz en terminal de texto offline (sin entorno gráfico X11) que corre sobre la Raspberry Pi 5 vía SSH.
   - Decodifica telemetría UDP a 20 Hz, mide FPS reales del flujo TCP de la cámara y permite controlar la luz con la tecla `[L]` y calibrar con la tecla `[C]`.
4. **Validación con Banco de Baterías Portátil:**
   - Se validó el arranque en frío y la operación móvil del ESP32-S3 alimentado por un banco de baterías USB portátil, confirmando que el ciclo de inicialización completa la asociación Wi-Fi en $\sim 6\text{ a }10\text{ s}$ y mantiene la transmisión ininterrumpida sin sufrir apagados por corte de baja corriente (*low-current cutoff*).

---

## 13. Arquitectura Propuesta: Localización Visual Monocular Cooperativa sobre Mapa Previo 3D (2D-to-3D Relocalization / PnP-RANSAC)

### 13.1 Fundamentación Teórica del Problema Multi-Agente
En escenarios de colapso estructural o minería subterránea (*no-entry inspection*), el robot primario (mayor envergadura y capacidad de cómputo) genera un mapa métrico tridimensional mediante su sensor RGB-D **Orbbec Gemini 2** y el algoritmo **RTAB-Map SLAM**. Sin embargo, el robot secundario (de mínima envolvente para penetrar ductos estrechos) no puede cargar una cámara de profundidad masiva ni un escáner LIDAR debido a restricciones de peso ($<650\text{ g}$) y volumen.

Para resolver la estimación de la pose tridimensional del robot explorador dentro del mapa de la mina, se formula el esquema de **Relocalización Visual Monocular 2D-to-3D**:

```
[ ROBOT PRIMARIO: MAPEO 3D RGB-D ]             [ ROBOT SECUNDARIO: EXPLORACIÓN ]
Cámara Orbbec Gemini 2 (RGB-D + IMU)            Cámara Monocular Mini UVC (1 MP)
                 │                                               │
                 ▼                                               ▼
     RTAB-Map 3D (hexapod_mapa.db)                 Fotogramas 2D (480x320 @ 15 FPS)
  - Keyframes con descriptores ORB/SIFT                          │
  - Landmarks 3D métricos: P_3D = (X, Y, Z)                       │
  - Diccionario Bag of Words (BoW)                               │
                 │                                               │
                 └───────────────────────┬───────────────────────┘
                                         ▼
                     [ PROCESAMIENTO EN RASPBERRY PI 5 ]
                     1. Búsqueda de lugar en BoW (Loop Closure)
                     2. Correspondencias 2D ↔ 3D (Feature Matching)
                     3. Estimación geométrica PnP-RANSAC con matriz K
                                         │
                                         ▼
                    Pose 6-DoF del Secundario en el Marco Global:
                    TF: map ──► secondary_robot/base_link
```

### 13.2 Formulación Matemática (Perspective-n-Point con RANSAC)
1. **Base de Datos 3D de Referencia:**
   El mapa generado por el primario almacena un conjunto de puntos tridimensionales $\mathbf{P}_i = [X_i, Y_i, Z_i]^T \in \mathbb{R}^3$ expresados en el marco global del mapa (`map`), asociados a descriptores visuales invariantes a escala y rotación (ORB).
2. **Observación Monocular 2D del Secundario:**
   La cámara del secundario captura una imagen donde se extraen puntos 2D $\mathbf{p}_i = [u_i, v_i]^T$ en coordenadas de píxel.
3. **Optimización PnP (Perspective-n-Point):**
   Conocida la matriz de parámetros intrínsecos de la cámara monocular $\mathbf{K}$:
   $$\mathbf{K} = \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}$$
   el algoritmo busca la matriz de rotación $\mathbf{R} \in \mathbb{SO}(3)$ y el vector de traslación $\mathbf{t} \in \mathbb{R}^3$ que minimizan el error de reproyección cuadrático medio:
   $$\{\mathbf{R}^*, \mathbf{t}^*\} = \arg\min_{\mathbf{R}, \mathbf{t}} \sum_{i \in \text{inliers}} \left\| \mathbf{p}_i - \pi\left( \mathbf{K} \cdot (\mathbf{R} \mathbf{P}_i + \mathbf{t}) \right) \right\|^2$$
   donde $\pi([x, y, z]^T) = [x/z, y/z]^T$ es la función de proyección en perspectiva estándar, y el filtro **RANSAC (Random Sample Consensus)** descarta correspondencias falsas generadas por reflejos o polvo minero.

### 13.3 Requisitos de Implementación e Integración en ROS 2 Jazzy
1. **Calibración Intrínseca de la Cámara Monocular:** Se debe realizar una calibración geométrica de la cámara UVC mediante un patrón de ajedrez (*checkerboard*) con el nodo oficial `camera_calibration` de ROS 2 para fijar la matriz $\mathbf{K}$ y los coeficientes de distorsión radial-tangencial $(k_1, k_2, p_1, p_2)$.
2. **Condiciones Operativas de Campo:**
   - **Iluminación Activa:** La cámara monocular del secundario depende de la reflectancia de la roca; por ello, la activación del **LED WS2812 de 100% brillo blanco (GPIO 48)** es condición obligatoria para la extracción de descriptores visuales en galerías subterráneas.
   - **Traslape Visual de Escena:** La relocalización opera cada vez que el robot secundario apunta su campo visual hacia un sector del túnel previamente registrado por la Orbbec del robot primario.
3. **Fusión Multirrobot en ROS 2:**
   Una vez resuelta la pose, el nodo puente publica la transformada `map -> secondary_robot/base_link` y asocia las lecturas de gas del sensor MiCS-5524 para renderizar un **Mapa de Calor 3D de Toxicidad de Gases (Gas Concentration Heatmap)** directamente sobre la nube de puntos de la mina en RViz 2.

---

## 14. Cinemática y Control Articular del Hexápodo Primario: Postura Semi-extendida (HOME 3)

### 14.1 Justificación Mecánica: De HOME 2 a HOME 3
En los ensayos preliminares de marcha trípode con la postura agachada (**HOME 2**), se evidenció una degradación térmica y sobrecarga mecánica en los servomotores MG996R del fémur:
- **Geometría en HOME 2:** Fémur a $\approx +30^\circ$, Tibia plegada a $\approx -81^\circ$. El brazo de palanca horizontal entre el eje del fémur y el punto de contacto del pie era de **$153\text{ mm}$**.
- **Demanda de Par:** En un robot de $3\text{ kg}$ en marcha trípode ($12.5\text{ N}$ en la extremidad central de apoyo), el torque estático exigido al fémur alcanzaba:
  $$\tau_{\text{fémur, HOME2}} \approx 12.5\text{ N} \times 0.153\text{ m} \approx 1.89\text{ N}\cdot\text{m} \quad (19.3\text{ kgf}\cdot\text{cm})$$
- Como el par de bloqueo (*stall*) del servo MG996R a 6V es de solo $1.08\text{ N}\cdot\text{m}$ ($11\text{ kgf}\cdot\text{cm}$), los motores entraban en régimen de fatiga térmica con pérdida de sujeción articular (falla experimental observada en Fémur 6).

### 14.2 Formulación de la Postura Semi-extendida (HOME 3)
Para preservar la integridad de los actuadores y optimizar la autonomía energética:
1. **Configuración Articular:** Fémures a $\approx \pm 50^\circ$ y Tibias a $\approx \mp 47^\circ$ (relación semiextendida equilibrada en ambos eslabones).
2. **Elevación y Despeje:** Eleva el chasis (`base_link`) a $194\text{ mm}$ sobre el terreno y recoge radialmente los puntos de apoyo hacia el centro de gravedad.
3. **Reducción del Brazo de Palanca:** El brazo de momento horizontal del fémur se reduce de $153\text{ mm}$ a **$36 - 37\text{ mm}$**.
4. **Alivio de Par:**
   $$\tau_{\text{fémur, HOME3}} \approx 0.46\text{ N}\cdot\text{m} \quad (4.7\text{ kgf}\cdot\text{cm}) \implies \mathbf{75.6\%\text{ de reducción de par}}$$
   $$\tau_{\text{tibia, HOME3}} \approx 0.20\text{ N}\cdot\text{m} \quad (2.0\text{ kgf}\cdot\text{cm}) \implies \mathbf{80.8\%\text{ de reducción de par}}$$
5. **Resultado Operativo:** Los 18 servomotores MG996R operan por debajo del $45\%$ de su capacidad nominal, eliminando sobrecalentamientos y garantizando estabilidad estática con un margen al triángulo de apoyo de $> 72\text{ mm}$.

---

## 15. Modelado Físico-Matemático, Extracción de Constantes ($A, B$) e Intercalibración Cruzada del Sensor de Gas MQ-9 (Robot Primario)

### 15.1 Cadena de Transducción de Voltaje Analógico a Resistencia ($R_s$)
En el robot primario, el sensor semiconductor **MQ-9** (Hanwei Electronics) se adquiere a través del canal `A0` del co-procesador esclavo **Arduino Nano** ($V_{CC} = 5.000\text{ V}$, ADC de 10 bits, $R_L = 10.0\text{ k}\Omega$):
1. **Voltaje Analógico:**
   $$V_{out} = \text{ADC} \times \left(\frac{5.000\text{ V}}{1023}\right)$$
2. **Resistencia Superficial del Semiconductor ($R_s$):**
   $$R_s = R_L \cdot \left(\frac{V_{CC} - V_{out}}{V_{out}}\right)$$
3. **Calibración Basal en Aire Limpio ($R_0$):**
   De acuerdo con la curva característica del fabricante (**Fig. 1 del Datasheet Hanwei MQ-9**), la relación en aire limpio respecto a la resistencia de referencia $R_0$ (definida a $1000\text{ ppm}$ de GLP) es $\left(R_s / R_0\right)_{\text{aire}} \approx 9.80$. Por tanto:
   $$R_0 = \frac{R_{s,\text{aire}}}{9.80}, \quad \text{Ratio} = \frac{R_s}{R_0}$$

### 15.2 Significado Físico y Obtención Analítica de las Constantes $A$ y $B$
La respuesta de quimisorción del $\text{SnO}_2$ sigue la ley de potencias de Wolkenstein-Clifford:
$$\text{ppm} = A \cdot \left(\frac{R_s}{R_0}\right)^B$$
Al aplicar logaritmos base 10 en ambos miembros, se obtiene la ecuación de una recta en el plano log-log del datasheet:
$$\log_{10}(\text{ppm}) = \log_{10}(A) + B \cdot \log_{10}\left(\frac{R_s}{R_0}\right)$$

1. **Constante $B$ (Pendiente Logarítmica / Velocidad Catalítica):**
   - Representa la inclinación de la recta en la gráfica log-log y cuantifica la sensibilidad con que disminuye la resistencia del $\text{SnO}_2$ al incrementarse la concentración de gas reductor ($B < 0$).
   - Dados dos puntos $P_1 = (\text{ppm}_1, \text{Ratio}_1)$ y $P_2 = (\text{ppm}_2, \text{Ratio}_2)$ leídos de la curva del datasheet:
     $$B = \frac{\log_{10}(\text{ppm}_2) - \log_{10}(\text{ppm}_1)}{\log_{10}(\text{Ratio}_2) - \log_{10}(\text{Ratio}_1)}$$
2. **Constante $A$ (Factor de Escala / Intercepto en $R_s/R_0 = 1$):**
   - Representa la concentración en $\text{ppm}$ necesaria para que la resistencia del sensor iguale exactamente a la resistencia de referencia ($R_s/R_0 = 1 \implies \text{ppm} = A$):
     $$A = \frac{\text{ppm}_1}{(\text{Ratio}_1)^B}$$

#### Ejemplo de Cálculo Paso a Paso para Etanol (Alcohol):
- **Puntos extraídos:** $P_1 = (1000\text{ ppm}, 2.40)$ y $P_2 = (5000\text{ ppm}, 1.20)$.
- **Cálculo de $B$:**
  $$B = \frac{\log_{10}(5000) - \log_{10}(1000)}{\log_{10}(1.20) - \log_{10}(2.40)} = \frac{3.69897 - 3.00000}{0.07918 - 0.38021} = \frac{0.69897}{-0.30103} = \mathbf{-2.322}$$
- **Cálculo de $A$:**
  $$A = \frac{1000}{(2.40)^{-2.322}} = 1000 \times (2.40)^{2.322} = 1000 \times 7.630 = \mathbf{7630.0}$$
- **Ecuación resultante:** $\text{ppm}_{\text{etanol}} = 7630.0 \cdot \left(\frac{R_s}{R_0}\right)^{-2.322}$

| Gas Analito | Punto $P_1 (\text{ppm}_1, \text{Ratio}_1)$ | Punto $P_2 (\text{ppm}_2, \text{Ratio}_2)$ | Exponente $B$ | Factor de Escala $A$ | Ecuación de Concentración ($\text{ppm}$) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Etanol (Alcohol)** | $(1000\text{ ppm}, 2.40)$ | $(5000\text{ ppm}, 1.20)$ | **$-2.322$** | **$7630.0$** | $\text{ppm} = 7630.0 \cdot (R_s/R_0)^{-2.322}$ |
| **Monóxido de Carbono ($\text{CO}$)** | $(100\text{ ppm}, 1.70)$ | $(1000\text{ ppm}, 0.58)$ | **$-2.244$** | **$599.65$** | $\text{ppm} = 599.65 \cdot (R_s/R_0)^{-2.244}$ |
| **Gas Licuado (GLP / LPG)** | $(1000\text{ ppm}, 1.00)$ | $(5000\text{ ppm}, 0.30)$ | **$-2.186$** | **$1000.5$** | $\text{ppm} = 1000.5 \cdot (R_s/R_0)^{-2.186}$ |
| **Metano ($\text{CH}_4$)** | $(1000\text{ ppm}, 1.40)$ | $(5000\text{ ppm}, 0.20)$ | **$-2.648$** | **$4269.6$** | $\text{ppm} = 4269.6 \cdot (R_s/R_0)^{-2.648}$ |

### 15.3 Método Oficial de Calibración Adoptado para el MQ-9 (Calibración Basal In-Situ en Aire Limpio)
Para el desarrollo y defensa de la tesis, se establece como **método oficial y definitivo de calibración del sensor MQ-9** la **Calibración Basal Unipuntual en Aire Limpio (*Zero-Gas In-Situ Baseline Calibration*)**:
1. **Procedimiento Operativo:**
   - Se energiza el sensor MQ-9 a $5.0\text{ V}$ en un ambiente ventilado con **aire limpio** (zona segura previa al ingreso a la labor o área de prueba) hasta alcanzar su equilibrio térmico catalítico.
   - Se ejecuta la orden de calibración (al arranque del Arduino Nano o presionando la tecla **`[C]`** en el software de monitoreo, que envía el comando `'c'` por puerto serie).
   - El firmware toma 250 lecturas consecutivas en aire limpio para fijar la tensión de referencia $V_0$, calcula la resistencia en aire limpio $R_{s,\text{aire}} = R_L \left(\frac{V_{CC} - V_0}{V_0}\right)$ y establece ese valor como el **punto de referencia oficial** del sensor: $R_0 = \frac{R_{s,\text{aire}}}{9.80}$ (equivalente a un ratio relativo unitario en aire limpio).
2. **Sustento Científico para la Memoria de Tesis:**
   - **Bârsan & Weimar (2001, *Journal of Electroceramics*):** Demuestran que en semiconductores de $\text{SnO}_2$, la pendiente logarítmica $B$ de la ley de potencias depende únicamente de la cinética estequiométrica superficial y permanece invariante entre sensores del mismo modelo; toda la dispersión de fabricación ($2\text{ k}\Omega - 20\text{ k}\Omega$) recae sobre el factor de escala basal $R_0$.
   - **Burgués & Marco (2018, *Sensors and Actuators B: Chemical*):** Establecen que en robótica móvil de inspección, la calibración de línea base en aire limpio (*Zero-Gas Reference*) al inicio de cada misión cancela la dispersión geométrica del lote y compensa la deriva por temperatura y humedad ambiental del entorno de operación, permitiendo aplicar directamente las curvas características del fabricante sin requerir cámaras herméticas de laboratorio.

---

## 16. Defensa Teórica del Sensado de Gases, Auditoría MQ-9 vs. MiCS-5524 y Filtrado Híbrido en Cascada

### 16.1 Arquitectura Real de Filtrado Digital en Cascada (Verificada en Firmware y Sincronizada en Overleaf)
- **Hallazgo y corrección documental (29/11/2026):** Se verificó en los tres firmwares activos (`V2_firmware_esp32_camara_gas_luz.c`, `firmware_mics5524.ino` y `firmware_mq9_corriente_nano.ino`) que los filtros no operan en ramas paralelas independientes, sino en **cascada (serie)**:
  $$y_{\text{med}}[k] = \operatorname{mediana}\!\bigl(x[k], \dots, x[k-N+1]\bigr), \qquad y_{\text{ema}}[k] = \alpha \, y_{\text{med}}[k] + (1 - \alpha) \, y_{\text{ema}}[k-1]$$
- **Justificación de parámetros ($N = 5$, $\alpha = 0.20$ a $f_s = 20\text{ Hz}$, $T_s = 50\text{ ms}$):**
  - **Mediana móvil ($N = 5$):** Ventana impar mínima que rechaza hasta 2 picos impulsivos consecutivos (Wi-Fi/conmutación) antes de que entren al filtro lineal IIR (*Gallagher & Wise, 1981*), conservando $97.0\%$ de la cresta con retardo $\approx 200\text{ ms}$ ($< 2\text{ cm}$ a $8\text{ cm/s}$).
  - **EMA ($\alpha = 0.20$):** Pasabajos IIR de primer orden de costo $O(1)$ (*Oppenheim & Schafer, 2010*) con constante de tiempo $\tau \approx T_s (1 - \alpha)/\alpha = 0.20\text{ s}$ ($\ll t_{90} \approx 2\text{ s}$) y asentamiento práctico $\sim 1.0\text{ s}$, cubierto por la pausa de *stop-and-measure*; reduce el rizado en $-83.6\%$ ($\sigma_{\Delta V} = 4.96\text{ mV}$).
  - **Doble salida útil en telemetría:** Aunque se ejecuten en cascada, el firmware expone tanto `v_med` (detección rápida en avance) como `v_ema` (cálculo estable de ppm en parada).
- **Sincronización en Overleaf (commit `84e6105` en `main`):** Se actualizaron con redacción académica natural (`capitulo3NEW1.tex`, `capitulo6NEW1.tex` y `capitulo7NEW1.tex`, incluyendo `tab:comparativa_filtros_mics5524` y `fig:secundario_gas_mics5524`), eliminando toda referencia a "ramas paralelas".

### 16.2 Auditoría de Distribución por Robot e Inventario de Figuras de Sensores de Gas
- **Asignación de sensores:** **MQ-9** corresponde al **Hexápodo Primario** (Arduino Nano $\to$ Serial USB $115200\text{ bps}$ $\to$ Raspberry Pi 5); **MiCS-5524** corresponde al **Hexápodo Secundario** (ESP32-S3 $\to$ Wi-Fi STA/UDP puerto `5005` a $20\text{ Hz}$ $\to$ Raspberry Pi 5).
- **Estado actual en la tesis:**
  - **Cap. 6 (Diseño Tecnológico):** Ambos sensores están documentados (MQ-9 como `\paragraph` y MiCS-5524 como `\subsubsection`; pendiente opcional igualar jerarquía a `\subsubsection`).
  - **Cap. 7 (Resultados Preliminares):** El $100\%$ de los resultados experimentales de gas pertenecen al **MiCS-5524 (Secundario)**; el **Primario (MQ-9)** no tiene aún subsección ni gráfica de resultados (coherente con Cap. 10, donde su calibración experimental figura como pendiente).
- **Inventario de imágenes de sensores:**
  - **En Overleaf (`tesis_overleaf/images/`) — 3 figuras (todas del MiCS-5524 / Secundario):**
    1. `secundario_gas_mics5524.png` (`fig:secundario_gas_mics5524`): Registro en tiempo real ($R_0 = 4.45\text{ k}\Omega$, $R_L = 820\,\Omega$) con señal cruda, mediana y EMA en cascada hasta saturación del ADC ($3.142\text{ V}$).
    2. `secundario_gas_filtros_10cm.jpg` (`fig:secundario_gas_filtros_10cm`): Respuesta temporal de $37\text{ s}$ ante pulsos a $10\text{ cm}$.
    3. `secundario_gas_distancias.jpg` (`fig:secundario_gas_distancias`): Comparativa EMA a $5$, $10$ y $15\text{ cm}$ ($25\text{ s}$).
  - **Fuera de Overleaf (`pruebas/sensor_gas/firmware_mq9_corriente_nano/`) — 2 figuras analíticas del MQ-9 (Primario):**
    1. `fig1_curva_sensibilidad_mq9_original.png` (curva del datasheet).
    2. `grafica_regresion_mq9_datasheet.png` (ajuste log-log de constantes $A, B$).

### 16.3 Puntos Clave de Defensa Oral del Subsistema de Gases
1. **Física MOX ($\text{SnO}_2$):** Quimisorción de $\text{O}_2$ a $\sim 300\,^\circ\text{C}$, caída de $R_s$ ante gases reductores y ley de Wolkenstein-Clifford $R_s/R_0 = A \cdot C^{-B}$.
2. **Transducción y saturación:** Divisor resistivo ($R_L = 820\,\Omega$ en MiCS-5524; $R_L = 10\text{ k}\Omega$ en MQ-9); saturación eléctrica del ADC ESP32-S3 en $3.142\text{ V}$ ($R_{s,\min} \approx 485\,\Omega$) frente a saturación química del datasheet.
3. **Comunicación entre robots:** Red autónoma con RPi 5 como Hotspot (`10.42.0.1`) y ESP32-S3 en modo STA (`10.42.0.53`); **UDP puerto `5005`** ($20\text{ Hz}$, $\sim 50\text{ B}$, latencia $< 5\text{ ms}$) para gas, **TCP puerto `81`** para video MJPEG, **HTTP puerto `80`** para `/calibrate` y `/light`; puente ROS 2 en `/secondary_robot/gas_telemetry` y `/secondary_robot/safety_alert` + caja negra CSV a $5\text{ Hz}$ (coordinación débil/supervisada, sin proyección 3D automática aún).
4. **Defensa metrológica y preguntas frecuentes:** *Zero-Gas Reference* (*Bârsan & Weimar, 2001*; *Burgués & Marco, 2018*), alcance de alerta temprana (*screening* bajo D.S. N° 024-2016-EM: $< 25$, $25\text{--}100$, $> 100\text{ ppm}$ $\text{CO}$) vs. análisis forense, uso de etanol en laboratorio por seguridad (criterio 6.1), sensibilidad cruzada reconocida como limitación MOX y *clamp* seguro ($0.05\text{--}3.10\text{ V}$) ante desconexión.

---

## 16. Actualización de Diapositivas de Sustentación y Recursos Gráficos (29/11/2026)

Esta sección registra los textos finales, cifras verificadas para defensa ante el jurado, convenciones de diseño y ecuaciones renderizadas para la presentación en Google Slides (`.PPTX`).

### 16.1 Diapositiva 2 — Problemática (Alineada con `capitulo1NEW1.tex`)
- **Cambios clave respecto a la versión anterior:**
  - Se retiró la cifra desactualizada de *147 víctimas mortales (2015–2020)* porque ya no figura en el informe actual en Overleaf.
  - Se amplió el alcance de solo minería subterránea a **espacios confinados, galerías subterráneas, túneles reducidos, recintos industriales y estructuras colapsadas tras sismos o incendios**.
  - Se incorporaron los umbrales críticos ($\text{O}_2 < 19.5\%$, límite ocupacional de $\text{CO} = 25\text{ ppm}$ frente a concentraciones letales $\ge 1200\text{ ppm}$), las normas (**D.S. N° 024-2016-EM**, **OSHA 29 CFR 1910.146**, **NFPA 350**), y la brecha operativa del monitoreo manual a pie con detectores portátiles.
- **Cifras verificadas de siniestralidad para respuesta ante el jurado:**
  - **Perú (mayo de 2023, citado en Overleaf como `MINEM_Yanaquihua_2023`):** **27 trabajadores fallecidos** por asfixia e intoxicación aguda por $\text{CO}$ en el socavón *Esperanza I* de la unidad minera **Yanaquihua** (Condesuyos, Arequipa).
  - **Perú (2024–2025, contexto verbal MINEM/OSINERGMIN):** ~15–17 fallecidos totales/año en gran y mediana minería formal, mientras que los eventos múltiples por gaseamiento persisten en pequeña minería y minería artesanal.
  - **Internacional — Espacios confinados fuera de minería (2011–2018, respaldo verbal BLS/NIOSH/OSHA):** **1,030 trabajadores fallecidos** en EE. UU. (~129/año), donde hasta un **60 %** de las víctimas en espacios confinados corresponden a rescatistas que ingresan sin verificar la atmósfera.
- **Pregunta de formulación de cierre:**
  > *¿Cómo realizar el mapeo espacial y la verificación previa de gases tóxicos en zonas ciegas, inestables o de sección reducida sin exponer al personal humano a ingresar en ellas?*

### 16.2 Diapositiva de Requerimientos Mecánicos (Alineada con Tabla 6.1 de `capitulo6NEW1.tex`)
- **Estructura de lámina (2 columnas):**
  - **Izquierda (3 ejes bajo ISO/IEC/IEEE 29148):** Geometría y acceso (`REQ-MEC-01` a `02`), Dinámica y locomoción (`REQ-MEC-03` a `05`), Manufactura y costo (`REQ-MEC-06` a `07`, enlazando a la matriz VDI 2225).
  - **Derecha (tabla simplificada de 4 columnas):** `Código` | `Parámetro` | `Valor límite` | `Aplica` (omitiendo la 5.ª columna descriptiva larga para legibilidad).
- **Errata detectada pendiente de corregir en Overleaf:** En `tesis_overleaf/secciones/capitulo6NEW1.tex` (línea 13) el párrafo introductorio indica *"en diez requerimientos"*, pero la Tabla 6.1 contiene **siete** (`REQ-MEC-01` a `REQ-MEC-07`, como señala la línea 44).

### 16.3 Diapositiva 8 — Marco Teórico: Detección de gases y conversión de V a ppm
- **Texto aprobado:**
  > *Ante gases reductores, la capa semiconductora ($\text{SnO}_2$) disminuye su resistencia $R_s$, variación que un divisor de tensión con $R_L$ convierte en un voltaje medible $V_{\text{out}}$. Al combinar este divisor con la ley potencial de Wolkenstein–Clifford (normalizada respecto a aire limpio, $R_0$), se obtiene la conversión directa de $V_{\text{out}}$ a concentración en $\text{ppm}$ [7].*
- **Nota para defensa oral:** Al aumentar el gas, baja $R_s$ y sube $V_{\text{out}}$; como el exponente $B < 0$, al disminuir el cociente $(V_{CC} - V_{\text{out}})/V_{\text{out}}$ elevado a una potencia negativa, la concentración $C(\text{ppm})$ aumenta.
- **Ecuaciones PNG transparentes generadas (400 DPI, estilo Cambria):**
  - `docs/ecuaciones_diapo/ec1_wolkenstein.png` — $C(\mathrm{ppm}) = A \cdot (R_s / R_0)^B$
  - `docs/ecuaciones_diapo/ec2_divisor.png` — $V_{\mathrm{out}} = V_{CC}\left(\frac{R_L}{R_s + R_L}\right)$
  - `docs/ecuaciones_diapo/ec3_final.png` — $C(\mathrm{ppm}) = A \cdot \left[\frac{R_L}{R_0}\left(\frac{V_{CC} - V_{\mathrm{out}}}{V_{\mathrm{out}}}\right)\right]^B$

### 16.4 Diapositiva 9 — Marco Teórico / Metodológico: Filtro de señales (Agnóstico a componentes)
- **Regla aplicada:** Se omitieron referencias específicas de hardware/diseño (`Wi-Fi`, microcontrolador, $N=5$, $\alpha=0.20$) para mantener consistencia con el Marco Teórico/Metodológico (los valores sintonizados van en Diseño Tecnológico, Cap. 6).
- **Texto aprobado:**
  > *La señal digitalizada de sensores ambientales suele arrastrar picos impulsivos por interferencias electromagnéticas y ruido térmico de convección. Para atenuarlos con bajo costo computacional en sistemas embebidos, se plantea un filtrado híbrido en cascada: primero una mediana móvil que suprime valores atípicos preservando escalones reales durante el avance [8], seguida de un filtro exponencial (EMA, IIR de primer orden de costo $O(1)$) que estabiliza la lectura en maniobras stop-and-measure [9]. Finalmente, se establece una zona muerta $3\sigma$ (criterio IUPAC) para evitar falsas alarmas por deriva basal [10].*
- **Ecuaciones PNG transparentes generadas (400 DPI, estilo Cambria):**
  - `docs/ecuaciones_diapo/ec4_mediana.png` — $y_{\mathrm{med}}[k] = \mathrm{mediana}(x[k], x[k-1], \dots, x[k-N+1])$
  - `docs/ecuaciones_diapo/ec5_ema.png` — $y_{\mathrm{ema}}[k] = \alpha \cdot y_{\mathrm{med}}[k] + (1 - \alpha) \cdot y_{\mathrm{ema}}[k-1]$
  - `docs/ecuaciones_diapo/ec6_lod_3sigma.png` — $\Delta_{\mathrm{LOD}} = 3\,\sigma_{\mathrm{basal}}$
- **Referencias asociadas (`referencias_clean.bib`):** `[8]` Gallagher & Wise (1981, *IEEE Trans. ASSP*); `[9]` Oppenheim & Schafer (2010) y Burgués et al. (2020, *Sens. Actuators B*); `[10]` Currie / IUPAC (1995) y Burgués, Jiménez-Soto & Marco (2018, *Anal. Chim. Acta*).









---

## 16. Validación Estructural por Elementos Finitos (FEA) de las Extremidades y Sustento de Requerimientos Mecánicos

### 16.1 Justificación del Enfoque Cuasi-Estático (Número de Froude)
Dado que la locomoción del hexápodo secundario ocurre a baja velocidad ($v \le 0.08\text{ m/s}$, $L_{\text{pata}} \approx 0.15\text{ m}$), el número de Froude resulta:
$$Fr = \frac{v^2}{g \cdot L_{\text{pata}}} = \frac{(0.08)^2}{9.81 \times 0.15} \approx 0.0043 \ll 1$$
Esto demuestra que las fuerzas gravitatorias del cuerpo dominan ($> 99\%$) sobre las fuerzas inerciales propias de los eslabones ($\approx 0.006\text{ N}$). Bajo la directriz **VDI 2206**, el dimensionamiento estructural se valida mediante análisis estático lineal con factor de amplificación dinámica $k_d = 1.50$ sobre 3 puntos de apoyo simultáneos (marcha en trípode):
$$F_z = k_d \cdot \frac{M_{\text{total}} \cdot g}{3}$$

### 16.2 Propiedades Conservadoras de Materiales FDM (Fusion 360 / SimScale)
Para reflejar la anisotropía entre capas de la impresión 3D FDM (3 perímetros), se adoptan propiedades mecánicas equivalentes conservadoras en lugar de las de plástico inyectado virgen:

| Material FDM | Densidad ($\rho$) | Módulo de Young ($E$) | Poisson ($\nu$) | Límite elástico ($\sigma_y$) | Resistencia tracción (UTS) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **PLA (FDM)** | $1.24\text{ g/cm}^3$ | $2700\text{ MPa}$ | $0.36$ | **$30.0\text{ MPa}$** | $40.0\text{ MPa}$ |
| **PETG (FDM)** | $1.27\text{ g/cm}^3$ | $2100\text{ MPa}$ | $0.38$ | **$35.0\text{ MPa}$** | $45.0\text{ MPa}$ |

*(En Autodesk Fusion, al no existir PETG por defecto, se replica duplicando `Plástico PET` en Favoritos y editando las propiedades mecánicas anteriores).*

### 16.3 Resultados Comparativos de Simulación FEA

#### A. Hexápodo Primario (SimScale — PLA, arquitectura *Chipo*)
- **Tensión de Von Mises máxima:** **`19.73 MPa`** (localizada en la zona distal de apoyo / cavidad del sensor de contacto), valor físicamente realista sin singularidades numéricas.
- **Factor de Seguridad mínimo:** **`FS = 1.52`** frente a PLA FDM conservador ($\sigma_y = 30\text{ MPa}$) y **`FS = 2.53`** frente a PLA estándar ($\sigma_y = 50\text{ MPa}$).
- **Distribución nominal (escala acotada `0 – 2 MPa`):** Más del `95 %` del volumen estructural (coxa, tibia y cuerpo del fémur) opera por debajo de **`1.2 MPa`** ($FS_{\text{nominal}} > 25$). Las concentraciones localizadas ($> 2\text{ MPa}$) se ubican en la punta distal y en el anillo articular fémur–tibia.

#### B. Hexápodo Secundario — Comparación de Posturas (Fusion 360 — Diseño 2, `8.0 N` vertical `+Z`)
| Parámetro | **Diseño 2 Extendida** | **Diseño 2 Retraída** | **Diseño 1 (ABS, `20 N` sobrecarga)** |
| :--- | :---: | :---: | :---: |
| **Material de simulación** | Plástico PET ($\sigma_y = 54.4\text{ MPa}$) | Plástico PET ($\sigma_y = 54.4\text{ MPa}$) | Plástico ABS ($\sigma_y = 20.0\text{ MPa}$) |
| **Carga vertical aplicada** | $8.00\text{ N}$ (`Radio 0.336 mm`) | $8.00\text{ N}$ (`Radio 0.336 mm`) | $20.00\text{ N}$ (en coxa) |
| **Desplazamiento máx. ($\delta_{\max}$)** | **$19.01\text{ mm}$** | **$11.18\text{ mm}$** (`-41.2 %`) | $18.67\text{ mm}$ |
| **Rigidez equivalente ($F/\delta$)** | **$0.421\text{ N/mm}$** | **$0.715\text{ N/mm}$** (`+70 %`) | $1.071\text{ N/mm}$ (postura vertical) |
| **Von Mises máx.** | $435.21\text{ MPa}$ *(singularidad)* | $497.48\text{ MPa}$ *(singularidad)* | $30.04\text{ MPa}$ |
| **Factor de seguridad mín.** | $0.125$ *(en arista fija)* | $0.109$ *(en arista fija, malla 10 %)* | $0.666$ |

- **Conclusión estructural (Diseño 2):** Retraer la pata reduce la deflexión distal en **41.2 %** y aumenta la rigidez en **70 %** al acortar el brazo de palanca horizontal. El cuerpo de tibia, fémur y coxa trabaja en zona azul de baja tensión; los picos $> 400\text{ MPa}$ corresponden a singularidades numéricas en aristas vivas de la coxa/contactos rígidos *Fijado* (confirmado al comprobar que el pico no varió al cambiar el radio de carga y aumentó al refinar el tamaño mínimo de malla de 20 % a 10 %).
- **Nota de coherencia para defensa:** Un empuje vertical de $8\text{ N}$ a un brazo de $0.10 - 0.15\text{ m}$ implica un momento de $0.8 - 1.2\text{ N}\cdot\text{m}$, superior al $\tau_{\text{stall}} = 0.0765\text{ N}\cdot\text{m}$ de referencia del N20; debe contextualizarse como prueba de sobrecarga estructural o revisarse el valor de $\tau_{\text{stall}}$ real de la reductora en los requerimientos.

### 16.4 Sustento Técnico de los 7 Requerimientos Mecánicos (`capitulo6NEW1.tex`, ISO/IEC/IEEE 29148)
1. **`REQ-MEC-01` (Envergadura `< 0.50 m` Prim., `≤ 0.30 m` Sec.):** Paso peatonal minero mínimo de $1.0\text{ m}$ (D.S. N° 024-2016-EM) para giro holgado del primario, y envolvente compacta del secundario para oquedades y grietas estrechas.
2. **`REQ-MEC-02` (Huella del chasis `≤ 120 × 90 mm`, Sec.):** Compromiso mínimo para alojar las 6 placas modulares ESP32 + ESP32-S3 + batería sin superar los `30 cm` totales ni causar colisiones entre patas.
3. **`REQ-MEC-03` (Masa `≤ 3.5 kg` Prim., `≤ 1.2 kg` Sec.; patas `< 45 %`):** Capacidad portante en marcha trípode (3 apoyos), autonomía de 1 hora y control del centro de masa/pares inerciales durante la fase de balanceo (*swing*).
4. **`REQ-MEC-04` (Margen de par articular $\tau_{\text{op}} \le 70\%$ de $\tau_{\text{stall}}$):** Reserva de 30 % de torque libre para evitar saturación térmica, bloqueo de actuadores o disparo del límite de corriente del driver (`DRV8876`).
5. **`REQ-MEC-05` (Separación `≥ 25 mm`, pendiente `≥ 8.7 %` / `5°`, $\dot{q}_{\max} \le 2.0\text{ rad/s}$):** Cero autocolisiones entre patas, estabilidad estática verificable en rampa de laboratorio y operación en régimen cuasi-estático ($Fr \ll 1$) sin vibraciones que degraden el SLAM.
6. **`REQ-MEC-06` (Tolerancia de fabricación `± 0.2 mm`):** Precisión alcanzable en FDM calibrada para ajuste concéntrico de ejes D de 3 mm, bujes, horns y pernos M3 sin holguras excesivas ni fractura por interferencia.
7. **`REQ-MEC-07` (Costo de estructura `≤ S/ 75.00 PEN` por plataforma):** Techo de 15 % del presupuesto base (~1 bobina de filamento), asegurando bajo costo para pequeña minería y reposición rápida de piezas en `< 24 h`.

---

## 17. Presentación de Sustentación, Auditoría de Diapositivas y Guiones Orales (30/11/2026)

- **Documento maestro de guiones y revisión:** Ver [`docs/GUION_SUSTENTACION.md`](./docs/GUION_SUSTENTACION.md).
- **PPTX oficial en Google Drive:** `DESARROLLO DE UN SISTEMA ROBÓTICO COOPERATIVO INSPIRADO EN INSECTOS PARA EL MONITOREO EN ESPACIOS DE DIFÍCIL ACCESO.pptx` — File ID `1pHVCmf1w8JOzB1XpiyYtvkqEMrtrL-Ip` (122 láminas, propietario `alesky.alcarraz@utec.edu.pe`; descargar con plugin `gdrive` por ser archivo Office `.pptx`).
- **Observaciones clave de coherencia (`Slides 1–5` vs. Overleaf):**
  1. `Slide 1` (nota del asesor): vigilar el nivel de *"autonomía"* y *"cooperativo"*; priorizar la validación.
  2. `Slide 2` (Problemática): resumir el bloque de texto en 3 viñetas con cifras ($\text{O}_2 < 19.5\%$, $\text{CO} = 25\text{ ppm}$ TWA vs. $\ge 1200\text{ ppm}$ IDLH, Yanaquihua 2023) y llamadas `[1]`–`[4]` alineadas a `Fig. 1–3`.
  3. `Slide 3` (Objetivos): retirar *"unidades autónomas"* y *"en minería subterránea"* para igualar a `capitulo1NEW1.tex` (*"dos unidades"*, *"espacios de difícil acceso"*), y actualizar los porcentajes de avance (`70%`, `80%`, `20%`).
  4. `Slide 4` (Alcances): corregir typos `"enornos"` → `"entornos"` y `"bio inspirado"` → `"bioinspirado"`; recalcar ausencia de sellado IP65 (IEC 60529) y certificación IEC 60079.
  5. `Slide 5` (Estado del arte): corregir citas `[1, 2]` / `[3, 4]` a `[5, 6]` / `[7, 8]` / `[9]`, reemplazar `"UGV base"` por **Hexápodo primario** y acotar validación a $\text{CO}$ y etanol/combustibles.
  6. `Slide 11` (`REQ-MEC-01..07`): aclarar que `qmax ≤ 2.0 rad/s` corresponde a la **velocidad articular máxima** ($\dot{q}_{\max}$) y exponer la tabla en 3 bloques (geometría `01–02`, dinámica `03–05`, manufactura/costo `06–07`).
- **Presupuesto consolidado de referencia para defensa (Cap. 9):** $\text{S/ }4{,}738.00\text{ PEN}$ ($\approx \$1{,}263.47\text{ USD}$).
