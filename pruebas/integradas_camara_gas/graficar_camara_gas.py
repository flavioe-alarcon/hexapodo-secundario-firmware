"""
========================================================================================
Graficador y Analizador de Telemetría: Cámara + Sensor de Gas (MiCS-5524)
Tesis de Ingeniería Mecatrónica - UTEC 2026
Autores: Aleskyjubinsl Alcarraz, Flavio Alarcón, Alfredo Erazo
Asesor: Dante Inga Narváez

Genera figuras analíticas con calidad de publicación (300 DPI) a partir de los
archivos CSV de ensayos integrados de visión y sensado de gases:
  1. telemetria_camara_gas_*.csv  (Generado por visores OpenCV en PC)
  2. registro_mision_hexapodo.csv (Generado por nodo supervisor en Raspberry Pi 5)
========================================================================================
"""

import os
import sys
import csv
import warnings
from datetime import datetime

warnings.filterwarnings('ignore')

import numpy as np
import matplotlib.pyplot as plt

# Configuración estética universal y robusta para Windows / Linux
plt.rcParams['font.sans-serif'] = ['Arial', 'Segoe UI', 'Helvetica', 'sans-serif']
plt.rcParams['axes.edgecolor'] = '#94a3b8'
plt.rcParams['axes.linewidth'] = 0.9
plt.rcParams['grid.color'] = '#e2e8f0'
plt.rcParams['grid.linestyle'] = '--'
plt.rcParams['grid.alpha'] = 0.7


def seleccionar_archivo_gui():
    """Abre un diálogo nativo para elegir el archivo CSV interactivo."""
    import tkinter as tk
    from tkinter import filedialog
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    
    directorio_actual = os.path.dirname(os.path.abspath(__file__))
    archivo = filedialog.askopenfilename(
        title="Seleccionar archivo CSV de Cámara + Sensor de Gas",
        initialdir=directorio_actual,
        filetypes=[("Archivos CSV (*.csv)", "*.csv"), ("Todos los archivos (*.*)", "*.*")]
    )
    root.destroy()
    return archivo


def parsear_csv(ruta_csv):
    """
    Detecta automáticamente el formato del CSV (visor PC o nodo Raspberry Pi)
    y extrae las series de tiempo normalizadas.
    """
    if not os.path.exists(ruta_csv):
        raise FileNotFoundError(f"No existe el archivo: {ruta_csv}")

    with open(ruta_csv, mode='r', encoding='utf-8', errors='ignore') as f:
        lector = csv.reader(f)
        encabezados_crudos = next(lector, [])
        
    mapa_cols = {col.strip().lower(): col.strip() for col in encabezados_crudos}
    es_formato_rpi = 'timestamp_iso' in mapa_cols or 'v_med' in mapa_cols or 'rs_ohms' in mapa_cols

    t_seg = []
    v_raw = []
    v_med = []
    v_ema = []
    rs_ohm = []
    r0_ohm = []
    ratio = []
    gas_pct = []
    estados = []

    with open(ruta_csv, mode='r', encoding='utf-8', errors='ignore') as f:
        dict_lector = csv.DictReader(f)
        for fila in dict_lector:
            fila_low = {k.strip().lower(): v.strip() for k, v in fila.items() if k is not None}
            
            # 1. Tiempo
            val_t = None
            if 'unix_time' in fila_low and fila_low['unix_time']:
                try:
                    val_t = float(fila_low['unix_time'])
                except ValueError:
                    val_t = None
            
            if val_t is None:
                t_str = fila_low.get('timestamp_iso', fila_low.get('timestamp', ''))
                for fmt in ('%Y-%m-%d %H:%M:%S.%f', '%Y-%m-%dT%H:%M:%S.%f', '%Y-%m-%d %H:%M:%S', '%Y-%m-%dT%H:%M:%S'):
                    try:
                        dt = datetime.strptime(t_str, fmt)
                        val_t = dt.timestamp()
                        break
                    except ValueError:
                        continue
            
            if val_t is None:
                val_t = len(t_seg) * 0.1

            # 2. Variables de transducción
            try:
                vr = float(fila_low.get('v_raw', 0.0))
                vm = float(fila_low.get('v_mediana', fila_low.get('v_med', vr)))
                ve = float(fila_low.get('v_ema', vr))
                rs = float(fila_low.get('rs_ohm', fila_low.get('rs_ohms', 0.0)))
                r0 = float(fila_low.get('r0_ohm', fila_low.get('r0_ohms', 2300.0)))
                rat = float(fila_low.get('ratio', fila_low.get('ratio_r0_rs', 1.0)))
                pct = float(fila_low.get('gas_pct', fila_low.get('gas_intensity_pct', 0.0)))
                est = fila_low.get('estado_seguridad', '')
            except (ValueError, TypeError):
                continue

            t_seg.append(val_t)
            v_raw.append(vr)
            v_med.append(vm)
            v_ema.append(ve)
            rs_ohm.append(rs)
            r0_ohm.append(r0)
            ratio.append(rat)
            gas_pct.append(pct)
            estados.append(est)

    n = len(t_seg)
    if n == 0:
        raise ValueError("El archivo CSV no contiene filas de datos válidas.")

    t_seg = np.array(t_seg)
    t_rel = t_seg - t_seg[0]
    
    if np.any(np.diff(t_rel) < 0):
        idx_orden = np.argsort(t_rel)
        t_rel = t_rel[idx_orden]
        v_raw = np.array(v_raw)[idx_orden]
        v_med = np.array(v_med)[idx_orden]
        v_ema = np.array(v_ema)[idx_orden]
        rs_ohm = np.array(rs_ohm)[idx_orden]
        r0_ohm = np.array(r0_ohm)[idx_orden]
        ratio = np.array(ratio)[idx_orden]
        gas_pct = np.array(gas_pct)[idx_orden]
    else:
        v_raw = np.array(v_raw)
        v_med = np.array(v_med)
        v_ema = np.array(v_ema)
        rs_ohm = np.array(rs_ohm)
        r0_ohm = np.array(r0_ohm)
        ratio = np.array(ratio)
        gas_pct = np.array(gas_pct)

    return {
        't_s': t_rel,
        'v_raw': v_raw,
        'v_med': v_med,
        'v_ema': v_ema,
        'rs_ohm': rs_ohm,
        'r0_ohm': r0_ohm,
        'ratio': ratio,
        'gas_pct': gas_pct,
        'estados': estados,
        'es_rpi': es_formato_rpi,
        'muestras': n
    }


def graficar_datos(datos, ruta_csv, guardar_png=True, mostrar=True):
    """Genera la figura de 3 paneles de alta calidad para la memoria de tesis."""
    t = datos['t_s']
    v_raw = datos['v_raw']
    v_med = datos['v_med']
    v_ema = datos['v_ema']
    rs_ohm = datos['rs_ohm']
    r0_ohm = datos['r0_ohm']
    ratio = datos['ratio']
    gas_pct = datos['gas_pct']
    n = datos['muestras']
    
    duracion = t[-1] if n > 1 else 0.0
    fs_media = (n / duracion) if duracion > 0 else 0.0

    idx_max_v = np.argmax(v_med)
    t_pico = t[idx_max_v]
    v_max = v_med[idx_max_v]
    ratio_max = ratio[idx_max_v]
    gas_max = gas_pct[idx_max_v]
    v_base = np.percentile(v_med, 5)

    nombre_archivo = os.path.basename(ruta_csv)
    origen_txt = "Supervisor Raspberry Pi 5" if datos['es_rpi'] else "Visor OpenCV / Telemetría PC"

    print("=" * 75)
    print(f" REPORTE ANALÍTICO: CÁMARA + SENSOR DE GAS ({nombre_archivo})")
    print(f" - Origen de datos:        {origen_txt}")
    print(f" - Muestras procesadas:    {n:,} puntos")
    print(f" - Duración de prueba:     {duracion:.2f} s ({duracion/60:.2f} min)")
    print(f" - Frecuencia de muestreo: {fs_media:.2f} Hz")
    print(f" - Línea base (V_base):    {v_base:.3f} V")
    print(f" - Voltaje pico alcanzado: {v_max:.3f} V en t = {t_pico:.1f} s")
    print(f" - Ratio máximo (R0/Rs):   {ratio_max:.2f}x")
    print(f" - Intensidad máxima gas:  {gas_max:.1f} %")
    print("=" * 75)

    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(11.5, 9.2), sharex=True)
    fig.patch.set_facecolor('#ffffff')

    # -------------------------------------------------------------------------
    # Panel 1: Voltaje de Transducción y Comparativa de Filtrado Digital
    # -------------------------------------------------------------------------
    ax1.plot(t, v_raw, color='#94a3b8', alpha=0.55, linewidth=0.8, label='Voltaje Crudo V_raw (Ruido ADC)')
    ax1.plot(t, v_med, color='#1e40af', linewidth=1.6, label='Filtro Mediana V_med (N=5, Navegación)')
    ax1.plot(t, v_ema, color='#dc2626', linestyle='--', linewidth=1.3, label='Filtro EMA V_ema (alpha=0.20)')
    
    ax1.axhline(3.142, color='#7f1d1d', linestyle=':', linewidth=1.1, label='Saturación ADC (3.14 V)')
    ax1.axhline(v_base, color='#059669', linestyle=':', linewidth=1.0, alpha=0.8, label=f'Línea base ({v_base:.2f} V)')
    
    ax1.scatter([t_pico], [v_max], color='#b91c1c', s=60, zorder=5)
    ax1.annotate(f'Pico: {v_max:.3f} V\n(t = {t_pico:.1f} s)',
                 xy=(t_pico, v_max), xytext=(t_pico + (duracion*0.03), v_max - 0.35),
                 arrowprops=dict(facecolor='#b91c1c', shrink=0.08, width=1.0, headwidth=5),
                 fontsize=9, fontweight='bold', color='#7f1d1d',
                 bbox=dict(boxstyle='round,pad=0.3', facecolor='#fee2e2', edgecolor='#f87171', alpha=0.9))

    ax1.set_ylabel('Voltaje ADC (V)', fontsize=10, fontweight='bold', color='#1e293b')
    ax1.set_ylim(min(0.8, np.min(v_raw) - 0.1), max(3.3, np.max(v_raw) + 0.15))
    ax1.grid(True)
    ax1.legend(loc='upper right', framealpha=0.9, fontsize=8.5, ncol=2)
    ax1.set_title(f"Ensayo Integrado de Sensado de Gases (MiCS-5524) y Visión UVC — {nombre_archivo}\n"
                  f"Muestras: {n:,} | Duración: {duracion:.1f} s | Frecuencia: {fs_media:.1f} Hz | Origen: {origen_txt}",
                  fontsize=11, fontweight='bold', color='#0f172a', pad=10)

    # -------------------------------------------------------------------------
    # Panel 2: Resistencia Dinámica del Sensor (Rs vs R0)
    # -------------------------------------------------------------------------
    rs_kohm = rs_ohm / 1000.0
    r0_kohm = r0_ohm / 1000.0
    r0_medio = float(np.median(r0_kohm))
    
    ax2.plot(t, rs_kohm, color='#0891b2', linewidth=1.5, label='Resistencia Superficial Rs(t) (kOhm)')
    ax2.axhline(r0_medio, color='#047857', linestyle='-.', linewidth=1.2, label=f'Línea Base R0 = {r0_medio:.2f} kOhm (Aire limpio)')
    
    ax2.fill_between(t, rs_kohm, r0_medio, where=(rs_kohm < r0_medio),
                     color='#06b6d4', alpha=0.18, label='Región de Quimisorción y Detección de Gas')

    ax2.set_ylabel('Resistencia (kOhm)', fontsize=10, fontweight='bold', color='#1e293b')
    ax2.grid(True)
    ax2.legend(loc='upper right', framealpha=0.9, fontsize=8.5)

    # -------------------------------------------------------------------------
    # Panel 3: Ratio Ascendente R0/Rs e Intensidad de Gas (%)
    # -------------------------------------------------------------------------
    color_ratio = '#4f46e5'
    color_gas = '#ea580c'
    
    ax3.plot(t, ratio, color=color_ratio, linewidth=1.6, label='Ratio Normalizado R0 / Rs (Sensibilidad)')
    ax3.set_ylabel('Ratio R0 / Rs', fontsize=10, fontweight='bold', color=color_ratio)
    ax3.tick_params(axis='y', labelcolor=color_ratio)
    ax3.grid(True)
    
    ax3_twin = ax3.twinx()
    ax3_twin.plot(t, gas_pct, color=color_gas, linestyle='--', linewidth=1.3, alpha=0.85, label='Intensidad Estimada Gas (%)')
    ax3_twin.set_ylabel('Intensidad de Gas (%)', fontsize=10, fontweight='bold', color=color_gas)
    ax3_twin.tick_params(axis='y', labelcolor=color_gas)
    ax3_twin.set_ylim(-2, 100)

    # Umbrales normativos de seguridad (D.S. 024-2016-EM / Minería)
    ax3.axhline(1.0, color='#10b981', linestyle=':', linewidth=1.0, alpha=0.7)
    ax3.axhline(1.5, color='#f59e0b', linestyle=':', linewidth=1.1, label='Umbral Alerta Precoz (R0/Rs = 1.5)')
    ax3.axhline(2.5, color='#ef4444', linestyle=':', linewidth=1.1, label='Umbral Crítico Evacuación (R0/Rs = 2.5)')

    lineas_1, etiquetas_1 = ax3.get_legend_handles_labels()
    lineas_2, etiquetas_2 = ax3_twin.get_legend_handles_labels()
    ax3.legend(lineas_1 + lineas_2, etiquetas_1 + etiquetas_2, loc='upper right', framealpha=0.9, fontsize=8.2, ncol=2)

    ax3.set_xlabel('Tiempo de Misión Relativo (s)', fontsize=10, fontweight='bold', color='#1e293b')
    ax3.set_xlim(0, duracion)

    plt.tight_layout()

    if guardar_png:
        nombre_salida = os.path.splitext(ruta_csv)[0] + '_analisis.png'
        plt.savefig(nombre_salida, dpi=300, bbox_inches='tight')
        print(f"[+] Gráfica de publicación guardada con éxito en:\n    {nombre_salida}")

    if mostrar:
        plt.show()

    plt.close(fig)
    return fig


if __name__ == '__main__':
    if len(sys.argv) > 1:
        ruta = sys.argv[1]
    else:
        ruta = seleccionar_archivo_gui()
        if not ruta:
            carpeta_local = os.path.dirname(os.path.abspath(__file__))
            archivos_csv = [f for f in os.listdir(carpeta_local) if f.endswith('.csv')]
            if archivos_csv:
                ruta = os.path.join(carpeta_local, archivos_csv[0])
            else:
                print("No se seleccionó ningún archivo.")
                sys.exit(0)

    try:
        datos = parsear_csv(ruta)
        graficar_datos(datos, ruta, guardar_png=True, mostrar=True)
    except Exception as e:
        print(f"\n[ERROR] Ocurrió una falla al procesar el archivo CSV:\n{e}")
        import traceback
        traceback.print_exc()
        input("\nPresiona Enter para cerrar...")
