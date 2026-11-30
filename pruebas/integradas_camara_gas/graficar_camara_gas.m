%% =========================================================================
% GRAFICADOR Y ANALIZADOR DE ENSAYOS: CÁMARA + SENSOR DE GAS (MiCS-5524)
% Tesis de Ingeniería Mecatrónica - UTEC 2026
% Autores: Aleskyjubinsl Alcarraz, Flavio Alarcón, Alfredo Erazo
% Asesor: Dante Inga Narváez
%
% Compatible con:
%   1. telemetria_camara_gas_*.csv  (Visor OpenCV en PC)
%   2. registro_mision_hexapodo.csv (Supervisor Headless Raspberry Pi 5)
% =========================================================================

clear; clc; close all;

%% 1. SELECCIÓN O DETECCIÓN DEL ARCHIVO CSV
[scriptPath, ~, ~] = fileparts(mfilename('fullpath'));
if isempty(scriptPath)
    scriptPath = pwd;
end

% Cuadro de diálogo para seleccionar archivo si no se define uno fijo
[fileName, pathName] = uigetfile({'*.csv', 'Archivos CSV (*.csv)'; '*.*', 'Todos los archivos'}, ...
    'Seleccionar CSV de Cámara + Sensor de Gas', scriptPath);

if isequal(fileName, 0)
    disp('[!] Operación cancelada por el usuario.');
    return;
end

csvFullPath = fullfile(pathName, fileName);
fprintf('>> Procesando archivo: %s\n', fileName);

%% 2. LECTURA Y DETECCIÓN AUTOMÁTICA DEL FORMATO
opts = detectImportOptions(csvFullPath);
opts.VariableNamingRule = 'preserve';
data = readtable(csvFullPath, opts);

varNames = data.Properties.VariableNames;
varNamesLower = lower(strtrim(varNames));

% Identificar si es formato Raspberry Pi o Visor PC
isRPi = any(contains(varNamesLower, 'unix_time')) || any(contains(varNamesLower, 'timestamp_iso'));

%% 3. EXTRACCIÓN Y NORMALIZACIÓN DE VARIABLES
% A. Vector de Tiempo
if any(contains(varNamesLower, 'unix_time'))
    idxT = find(contains(varNamesLower, 'unix_time'), 1);
    t_raw = data{:, idxT};
    t = t_raw - t_raw(1);
elseif any(contains(varNamesLower, 'timestamp'))
    idxT = find(contains(varNamesLower, 'timestamp'), 1);
    rawTime = data{:, idxT};
    if iscell(rawTime) || isstring(rawTime)
        dt = datetime(rawTime, 'InputFormat', 'yyyy-MM-dd HH:mm:ss.SSS');
        t = seconds(dt - dt(1));
    else
        t = (0:height(data)-1)' * 0.1;
    end
else
    t = (0:height(data)-1)' * 0.1;
end

% B. Voltajes de transducción
idxVraw = find(contains(varNamesLower, 'v_raw'), 1);
idxVmed = find(contains(varNamesLower, 'v_mediana') | strcmp(varNamesLower, 'v_med'), 1);
idxVema = find(contains(varNamesLower, 'v_ema'), 1);

v_raw = data{:, idxVraw};
if ~isempty(idxVmed), v_med = data{:, idxVmed}; else, v_med = v_raw; end
if ~isempty(idxVema), v_ema = data{:, idxVema}; else, v_ema = v_raw; end

% C. Resistencias (convertidas a kOhm)
idxRs = find(contains(varNamesLower, 'rs_ohm') | contains(varNamesLower, 'rs_ohms'), 1);
idxR0 = find(contains(varNamesLower, 'r0_ohm') | contains(varNamesLower, 'r0_ohms'), 1);

rs_kohm = data{:, idxRs} / 1000.0;
r0_kohm = data{:, idxR0} / 1000.0;
r0_base = median(r0_kohm);

% D. Ratio ascendente e intensidad de gas
idxRatio = find(contains(varNamesLower, 'ratio') | contains(varNamesLower, 'ratio_r0_rs'), 1);
idxGas = find(contains(varNamesLower, 'gas_pct') | contains(varNamesLower, 'gas_intensity_pct'), 1);

ratio = data{:, idxRatio};
gas_pct = data{:, idxGas};

%% 4. CÁLCULO DE MÉTRICAS ANALÍTICAS
nMuestras = length(t);
duracion = t(end);
fs_media = nMuestras / duracion;

[v_max, idxMax] = max(v_med);
t_pico = t(idxMax);
v_base = prctile(v_med, 5);
ratio_max = max(ratio);
gas_max = max(gas_pct);

fprintf('========================================================================\n');
fprintf(' REPORTE ANALÍTICO MATLAB: CÁMARA + GAS MiCS-5524\n');
fprintf(' Archivo:               %s\n', fileName);
fprintf(' Muestras totales:      %d puntos\n', nMuestras);
fprintf(' Duración de ensayo:    %.2f s (%.2f min)\n', duracion, duracion/60);
fprintf(' Frecuencia efectiva:   %.2f Hz\n', fs_media);
fprintf(' Voltaje base limpio:   %.3f V\n', v_base);
fprintf(' Voltaje pico máximo:   %.3f V (en t = %.1f s)\n', v_max, t_pico);
fprintf(' Ratio máximo (R0/Rs):  %.2fx\n', ratio_max);
fprintf(' Concentración pico:    %.1f %%\n', gas_max);
fprintf('========================================================================\n');

%% 5. GENERACIÓN DE GRÁFICA DE PUBLICACIÓN (3 PANELES)
fig = figure('Name', ['Ensayo Gas MiCS-5524 - ' fileName], ...
             'Color', [1 1 1], 'Position', [100, 80, 1100, 850]);

% Configuración global de fuentes
set(fig, 'DefaultAxesFontName', 'Segoe UI', 'DefaultAxesFontSize', 9.5);

% --- PANEL 1: VOLTAJES Y FILTRADO DIGITAL ---
ax1 = subplot(3, 1, 1);
hold(ax1, 'on');
plot(t, v_raw, 'Color', [0.6 0.65 0.72], 'LineWidth', 0.8, 'DisplayName', 'Voltaje Crudo V_{raw} (Ruido ADC)');
plot(t, v_med, 'Color', [0.12 0.25 0.68], 'LineWidth', 1.6, 'DisplayName', 'Filtro Mediana V_{med} (N=5)');
plot(t, v_ema, 'Color', [0.85 0.15 0.15], 'LineStyle', '--', 'LineWidth', 1.3, 'DisplayName', 'Filtro EMA V_{ema} (\alpha=0.20)');
yline(3.142, 'Color', [0.5 0.1 0.1], 'LineStyle', ':', 'LineWidth', 1.1, 'DisplayName', 'Saturación ADC (3.14 V)');
yline(v_base, 'Color', [0.02 0.6 0.4], 'LineStyle', ':', 'LineWidth', 1.0, 'DisplayName', sprintf('Línea base (%.2f V)', v_base));

plot(t_pico, v_max, 'ro', 'MarkerFaceColor', [0.75 0.1 0.1], 'MarkerSize', 7, 'HandleVisibility', 'off');
text(t_pico + duracion*0.02, v_max - 0.25, sprintf('Pico: %.3f V\nt = %.1f s', v_max, t_pico), ...
    'BackgroundColor', [1 0.9 0.9], 'EdgeColor', [0.9 0.4 0.4], 'FontWeight', 'bold', 'FontSize', 8.5);

ylabel('Voltaje (V)', 'FontWeight', 'bold');
ylim([min(0.8, min(v_raw)-0.1), max(3.3, max(v_raw)+0.15)]);
grid on; box on;
legend('Location', 'northeast', 'NumColumns', 2);
title(sprintf('Ensayo de Sensado de Gases (MiCS-5524) y Visión UVC — %s\nMuestras: %d | Duración: %.1f s | Fs: %.1f Hz', ...
    fileName, nMuestras, duracion, fs_media), 'FontWeight', 'bold', 'FontSize', 10.5);

% --- PANEL 2: RESISTENCIA DINÁMICA Rs vs R0 ---
ax2 = subplot(3, 1, 2);
hold(ax2, 'on');
area(t, rs_kohm, r0_base, 'FaceColor', [0.02 0.7 0.85], 'FaceAlpha', 0.18, ...
    'EdgeColor', 'none', 'DisplayName', 'Región de Quimisorción');
plot(t, rs_kohm, 'Color', [0.03 0.57 0.70], 'LineWidth', 1.5, 'DisplayName', 'Resistencia Superficial R_s(t)');
yline(r0_base, 'Color', [0.01 0.47 0.34], 'LineStyle', '-.', 'LineWidth', 1.2, ...
    'DisplayName', sprintf('Línea Base R_0 = %.2f k\\Omega', r0_base));

ylabel('Resistencia (k\Omega)', 'FontWeight', 'bold');
grid on; box on;
legend('Location', 'northeast');

% --- PANEL 3: RATIO R0/Rs E INTENSIDAD DE GAS % ---
ax3 = subplot(3, 1, 3);
yyaxis left;
plot(t, ratio, 'Color', [0.31 0.27 0.90], 'LineWidth', 1.6);
ylabel('Ratio Normalizado R_0 / R_s', 'FontWeight', 'bold');
grid on; box on;
yline(1.5, 'Color', [0.96 0.62 0.07], 'LineStyle', ':', 'LineWidth', 1.2);
yline(2.5, 'Color', [0.94 0.27 0.27], 'LineStyle', ':', 'LineWidth', 1.2);

yyaxis right;
plot(t, gas_pct, 'Color', [0.92 0.35 0.05], 'LineStyle', '--', 'LineWidth', 1.3);
ylabel('Intensidad de Gas (%)', 'FontWeight', 'bold');
ylim([-2 100]);

xlabel('Tiempo de Misión Relativo (s)', 'FontWeight', 'bold');
xlim([0 duracion]);

% Vincular ejes X para navegación y zoom simultáneo
linkaxes([ax1, ax2, ax3], 'x');

%% 6. GUARDAR IMAGEN EN ALTA RESOLUCIÓN (300 DPI)
[~, baseName, ~] = fileparts(fileName);
outputPng = fullfile(pathName, [baseName '_matlab_analisis.png']);
exportgraphics(fig, outputPng, 'Resolution', 300);
fprintf('>> Gráfica guardada con éxito en:\n   %s\n', outputPng);
