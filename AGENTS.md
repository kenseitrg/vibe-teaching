# Seismic Data Processing Course — Agent Guide

Teaching materials for an undergraduate course on seismic data processing.
The instructor is the subject-matter expert; the agent is a teaching assistant.

**Key constraint:** Students understand basic signal-processing math and seismic acquisition, but struggle with complicated math and programming. Every material must lower the barrier to understanding.

---

## Commands

All Python scripts run via `uv run python <script.py>`. Never use bare `python` or `python3`.

| Action | Command |
|--------|---------|
| Render notes to PDF | `uv run python scripts/render_lecture.py lecture_notes/en/termXX_lecYY_<topic>.en.md` |
| Build PPTX from outline | `uv run python scripts/build_slides.py slides/.../slide_outline.md -o slides/.../deck.pptx` |
| Lint wiki | `uv run python scripts/lint_wiki.py` |
| Lenient lint | `uv run python scripts/lint_wiki.py --warn-stub` |
| Extract text from paper | `uv run python scripts/extract_source_text.py papers/<topic>/<file> -o wiki/sources/_raw_text` |
| OCR (scanned PDFs) | `uv run python scripts/extract_source_text.py papers/... --ocr --no-mmproj-offload` |
| Install with OCR deps | `uv sync --extra ocr` |
| Run a figure script | `uv run python scripts/figures/termXX_lecYY/plot_<concept>.py` |

---

## File naming & directory layout

```
lecture_notes/
  en/term01_lec01_introduction_to_seismic_processing.en.md  # English
  ru/term01_lec01_introduction_to_seismic_processing.ru.md  # Russian translation
  derivations/term01_lec06/wiener_deconvolution_derivation.en.md          # Step-by-step math
scripts/figures/termXX_lecYY/plot_<concept>.py              # Self-contained matplotlib
figures/termXX_lecYY/termXX_lecYY_<concept>.png             # Output PNG
slides/termXX/lecYY_<topic>/slide_outline.md                # Slide plan
slides/termXX/lecYY_<topic>/lecYY_<topic>.pptx              # Generated deck
exercises/termXX_lecYY_<topic>.md                            # Concept checks
wiki/                                                        # Persistent knowledge base
```

**Figure scripts are self-contained.** Import only `numpy`, `scipy`, `matplotlib`. No shared utility modules. Use realistic seismic parameters (velocities 1500–3000 m/s, offsets 0–3000 m, depths 100–1000 m). Default size 10×6 in, 150 DPI, colorblind-friendly palettes.

---

## Known gotchas

- **Lecture 5 covers spectral analysis and frequency filtering.** It sits between Lecture 4 (advanced statics and the velocity-analysis link) and Lecture 6 (single-channel deconvolution). The earlier "no lec05" note was a temporary artefact of the deconvolution split into lec06/lec07.
- **No test framework.** No CI. The wiki linter is the only validation tool.
- **Git ignores everything in `papers/`** (*.pdf, *.pptx, *.docx), the OCR model (`/models/`, `*.gguf`), vendored `tools/llama.cpp/`, PI agent state (`.pi/*`, `.pi-subagents/*`), `.opencode/*`, and generated PDFs. Only Markdown sources and scripts are tracked.

---

## Bilingual workflow

1. Draft and iterate in English.
2. Once approved, translate to Russian in `lecture_notes/ru/`.
3. Keep both synchronized. Figure filenames are identical across languages.
4. For bilingual figures with different labels, use `.en.png` and `.ru.png` suffixes.

---

## Wiki conventions

Every wiki page needs YAML frontmatter:
```yaml
---
title: Page Title
status: draft    # stub | draft | reviewed | lecture-ready
sources:         # list of source page IDs
  - source_page_id
tags: [tag1, tag2]
---
```

After creating/updating any wiki page, update `wiki/index.md` and append to `wiki/log.md`.

---

## Notation glossary

Keep this consistent in figures and notes. Add new symbols here once settled.

| Symbol | Meaning | Russian term |
|--------|---------|--------------|
| $x(t)$ | Recorded seismic trace | сейсмическая трасса |
| $w(t)$ | Embedded seismic wavelet | зарегистрированный сейсмический импульс |
| $r(t)$ | Earth reflectivity series | последовательность коэффициентов отражения |
| $n(t)$ | Additive noise | аддитивный шум |
| $*$ | Convolution operator | оператор свёртки |
| $z$ | Unit-delay operator ($z$-transform) | оператор единичной задержки |
| $W(z)$ | $z$-transform of wavelet $w$ | $z$-преобразование импульса |
| $\varepsilon^2$ | Prewhitening constant | аддитивная константа отбеливания |
| $\phi_{xx}[k]$ | Autocorrelation of $x$ at lag $k$ | автокорреляция $x$ |
| $\phi_{dx}[k]$ | Cross-correlation of $d$ and $x$ | взаимная корреляция $d$ и $x$ |
| $\alpha$ | Prediction gap (samples) | интервал предсказания |
| $s_s(t)$ | Source-location wavelet | импульс источника |
| $r_r(t)$ | Receiver-location wavelet | импульс приёмника |
| $h_h(t)$ | Offset-class wavelet | компонента удаления |
| $c_c(t)$ | CDP-location wavelet | компонента ОСТ |
| $G$ | Surface-consistent design matrix | матрица поверхностно-согласованного решения |
| $f[n]$ | Prediction-error filter (PEF) | фильтр ошибки предсказания (ФОП) |
| $h[k]$ | Prediction filter coefficients | коэффициенты фильтра предсказания |
| $F(z)$ | Z-transform of PEF | $z$-преобразование ФОП |
| $H(z)$ | Z-transform of prediction filter | $z$-преобразование фильтра предсказания |
| $\mathbf{R}$ | Toeplitz autocorrelation matrix | теплицева автокорреляционная матрица |
| $\boldsymbol{\phi}_{dx}$ | Cross-correlation vector | вектор взаимной корреляции |
| $v_i$, $V_\text{int}$ | Interval velocity | интервальная скорость |
| $V_\text{avg}$ | Average velocity (vertical ray) | средняя скорость |
| $V_\text{rms}$ | RMS velocity (straight ray) | среднеквадратичная скорость |
| $V_\text{nmo}$ | NMO velocity | скорость NMO |
| $V_\text{stack}$ | Stacking velocity | скорость суммирования |
| $t_0$ | Zero-offset two-way time | двойное вертикальное время |
| $x$ | Source-receiver offset | удаление источник-приёмник |
| $\Delta t_\text{nmo}$ | NMO correction | кинематическая поправка |
| $S(t_0, V)$ | Semblance | сэмбланс |
| $V_\text{r}$ | Replacement velocity | скорость замещения |
| $\delta t$ | Delay time (refraction statics) | время задержки |
| $h$ | Weathering-layer thickness | мощность выветриванного слоя |
| $s_i$ | Source residual static | остаточная статика источника |
| $r_j$ | Receiver residual static | остаточная статика приёмника |
| $h_k$ | Offset-class residual moveout | остаточная кинематика на заданном удалении |
| $c_l$ | CMP structural term | структурная компонента ОСТ |
| $G$ | Design matrix for surface-consistent statics | матрица поверхностно-согласованных статических поправок |
| $\Delta t_\text{floating}$ | Floating-datum correction | поправка к плавающему уровню |
| $\Delta t_\text{smoothed}$ | Long-wavelength static component | длиннопериодная составляющая статики |
| $V_\text{apparent}$ | Apparent velocity from biased velocity analysis | кажущаяся скорость |
| $R$ | Reflection coefficient at normal incidence | коэффициент отражения |
| $\Delta t_w$ | Water-layer multiple period ($2h_w/v_w$) | период кратных волн водного слоя |
| $r_0$ | Free-surface reflection coefficient (≈ −1) | коэффициент отражения от свободной поверхности |
| $q$ | Parabolic Radon curvature (residual moveout parameter) | кривизна параболического преобразования Радона |
| $x_0(t)$ / $p_0(t)$ | Multiple-free (primary) response in SRME | однократная составляющая записи (без кратных) |
| $a(t)$ | SRME surface operator, $-[s(t)]^{-1}$ | поверхностный оператор SRME |
| $M(x_r, x_s)$ | Predicted multiple trace (SRME) | модельная трасса кратных (SRME) |
| $x_k$ | Downward reflection point / virtual source (DRP) | точка нижнего отражения (мнимый источник) |
| MCG | Multiple contribution gather | сбор кратных вкладов |
| DRP | Downward reflection point | точка нижнего отражения |
| $h_w$, $v_w$ | Water depth / water velocity | глубина воды / скорость в воде |
| IRLS | Iteratively re-weighted least squares | итеративно взвешенный метод наименьших квадратов |
| $Z$ | Acoustic impedance ($\rho v$) | акустический импеданс |
| $Q$ | Quality factor (inverse of absorption) | добротность |
| $G(t)$ | Amplitude gain function | функция усиления |
| $A_\text{rms}$ | RMS amplitude | среднеквадратичная амплитуда |
| $A_{ij}$ | Measured trace amplitude (source $i$, receiver $j$) | измеренная амплитуда трассы |
| $S_i$ | Source amplitude component in SCAC | амплитудная компонента источника |
| $R_j$ | Receiver amplitude component in SCAC | амплитудная компонента приёмника |
| $G_k$ | CMP/geology amplitude component in SCAC | амплитудная компонента ОСТ/геологии |
| $M_l$ | Offset amplitude component in SCAC | амплитудная компонента удаления |
| $v_\text{near}$ | Near-surface velocity for first-break QC | скорость ВЧР (скорость в верхней части разреза) |
| ВЧР | Near surface / upper part of section | верхняя часть разреза |
| NSM | Near-surface model | модель ВЧР |
| FBP | First-break picking | пикирование первых вступлений |
| Refracted waves | Refracted / head waves | рефрагированные волны |
| Ground roll | Surface-wave train on land records | конус поверхностных волн |
| Eigenstructure | Eigenvector decomposition of a matrix | набор собственных векторов |
| $V_R$ | Rayleigh-wave phase velocity | фазовая скорость поверхностной волны |
| $c(f)$ | Frequency-dependent phase velocity | фазовая скорость (зависит от частоты) |
| $U(f)$ | Group velocity | групповая скорость |
| $V_s$ | Shear-wave velocity | скорость поперечной волны |
| $V_p$ | Compressional-wave velocity | скорость продольной волны |
| $\mu$, $\lambda$ | Lamé parameters | параметры Ламе |
| $\rho$ | Density | плотность |
| $k$ | Wavenumber | волновое число |
| $\omega$ | Angular frequency | круговая частота |
| $D(f)$ | Dispersion curve | дисперсионная кривая |
| $n$ | Mode number | номер моды |
| $G(f, c)$, $P(f, c)$ | Dispersion spectrum / FK-MUSIC pseudo-spectrum | спектр дисперсии |
| $\hat{h}[n]$ | Adaptive filter coefficients | коэффициенты адаптивного фильтра |
| $\mathbf{e}(f, c)$ | Steering vector for FK-MUSIC at frequency $f$, test velocity $c$ | направляющий вектор FK-MUSIC |
| $\mathbf{E}_n$ | Noise subspace of cross-spectral matrix | шумовое подпространство кросспектральной матрицы |
| $\mathbf{R}_{mm}$ | Autocorrelation matrix of modeled surface wave | автокорреляционная матрица модельной поверхностной волны |
| $\mathbf{r}_{dm}$ | Cross-correlation vector between data and model | вектор взаимной корреляции данных и модели |
| $X_n(f)$ | Complex amplitude at frequency $f$, trace $n$ | комплексная амплитуда на частоте $f$, трасса $n$ |
| $p_x$, $p_y$ | Slowness components in $x$ and $y$ | компоненты медленности |
| $\sigma_i$ | $i$-th singular value | $i$-е сингулярное число |
| $\mathbf{U}$, $\mathbf{V}$ | Left and right singular vector matrices | матрицы левых и правых сингулярных векторов |
| $\boldsymbol{\Sigma}$ | Diagonal matrix of singular values | диагональная матрица сингулярных чисел |
| $\mathbf{H}(f)$ | Hankel matrix at frequency $f$ | матрица Ганкеля на частоте $f$ |
| $K$ | Rank truncation parameter | параметр усечения ранга |
| — | Broadband seismic data | широкополосные сейсмические данные |
| — | Octave | октава |
| — | Ghost (source / receiver) | волна-спутник (источника / приёмника) |
| — | Spectral notch | провал (нуль) спектра; интерференционный провал |
| — | Deghosting | подавление волн-спутников |
| — | Bubble oscillation / bubble pulse | пульсация газового пузыря; пузырьковый импульс |
| — | De-bubble | подавление пузырькового импульса |
| — | Airgun | пневмоисточник (пневматический излучатель) |
| — | Streamer | сейсмокоса |
| — | Designature | формирующая фильтрация |
| — | Hydrophone | гидрофон |
| — | Vertical particle velocity | вертикальная колебательная скорость частиц |
| — | Dual-sensor (PZ) streamer | двухкомпонентная (PZ) сейсмокоса |
| — | Upgoing / downgoing wavefield | восходящее / нисходящее волновое поле |
| — | Far-field signature | импульс (диаграмма) в дальней зоне |
| — | Comb filter | гребенчатый фильтр |
| $v_w$ | Water velocity (sound speed in water) | скорость звука в воде |
| — | Side lobe / central lobe | боковой / центральный лепесток |
| — | Tuning thickness | резонансная толщина (толщина настройки) |
| — | Minimum-phase wavelet | минимально-фазовый импульс |
| — | Spiking deconvolution | деконволюция сжатия |
| — | Predictive deconvolution | предсказывающая деконволюция |
| — | Colored reflectivity / colored deconvolution | окрашенность спектра коэффициентов отражения; окрашенная деконволюция |
| — | White reflectivity | белый спектр отражений |
| — | Wavelet shaping | формирование импульса |
| — | Spectral slope | наклон спектра |
| — | Amplitude recovery / spherical divergence | восстановление амплитуд / сферическое расхождение |
| — | Vibroseis source | вибросейсмический источник (вибратор) |
| — | Klauder wavelet | импульс Клаудера |
| — | Sweep | ЛЧМ-сигнал (свип) |
| — | Dynamite (buried charge) | взрывной источник (скважинный заряд ВВ) |
| — | Mixed-source survey | съёмка со смешанными источниками |
| — | Geophone | геофон |
| — | Moving-coil geophone | электродинамический (магнитоэлектрический) геофон |
| — | Accelerometer | акселерометр |
| — | MEMS sensor | МЭМС-датчик |
| $f_0$ | Natural frequency (geophone) | собственная частота (геофона) |
| $h$ | Damping factor (geophone) | коэффициент демпфирования (затухания) геофона |
| — | Coupling (receiver–ground) | контакт (геофона) с грунтом; связь с грунтом |
| — | DC response | отклик на нулевой частоте |
| — | Cultural noise | техногенные помехи |
| — | Noise burst | сильные шумы |
| — | Foothill data | данные предгорных зон |
| — | Permafrost | многолетнемёрзлые породы (криолитозона) |
| — | Heavy-tailed distribution | распределение с тяжёлыми хвостами |
| — | Outlier | выброс |
| — | Least absolute deviations | метод наименьших абсолютных отклонений (МНАА) |
| — | JOR (Jacobi over-relaxation) | метод Якоби со сверхрелаксацией |
| — | Well-to-seismic tie | сейсмостратиграфическая привязка |
| — | Synthetic seismogram | синтетическая сейсмограмма |
| — | AVO | АВО (амплитуда в зависимости от удаления) |
| — | VSP | вертикальное сейсмическое профилирование (ВСП) |
| — | MBWP (Model-Based Wavelet Processing) | модельно-ориентированная обработка импульса (MBWP) |
| FWI | Full-waveform inversion | полноволновая инверсия (ПВИ); FWI |
| RTM | Reverse-time migration | обратная временная миграция (RTM) |
| $m$, $X$ | Midpoint and signed full offset (migration lectures) | средняя точка и полное удаление со знаком |
| $P=(x_P,z_P)$ | Image point in a 2-D section | точка изображения на двумерном разрезе |
| $\delta$, $\alpha$ | True dip and apparent dip on a scaled depth section | истинный и кажущийся углы наклона |
| $\tau$ | Vertical two-way image time (migration) | вертикальное двойное время на изображении |
| $c=v/2$ | Exploding-reflector speed | скорость в модели взрывающейся границы |
| $T_s$, $T_r$ | Source and receiver one-way traveltimes to an image point | времена пробега от источника и от приёмника до точки изображения |
| $u_s$, $u_r$ | Source and receiver wavefields in RTM | волновые поля источника и приёмников в RTM |
| CIG | Common-image gather | сейсмограмма общей точки изображения |
| RMO | Residual moveout | остаточный кинематический сдвиг |
| $m$ | Earth model (gridded velocity/parameters) | модель среды (сеточная модель скоростей/параметров) |
| $d_\text{obs}$, $d_\text{cal}$ | Observed (field) / calculated (modelled) data | наблюдённые / расчётные (модельные) данные |
| $C(m)$, $E(m)$ | FWI misfit (objective) function | функция невязки (целевая функция) FWI |
| $\partial C/\partial m$ | FWI gradient | градиент FWI |
| $\|d_\text{obs} - d_\text{cal}\|^2$ | Least-squares waveform misfit | квадратичная невязка волновых полей |
| $T/2$ | Half-period (cycle-skip) criterion | критерий полупериода (соскок фазы) |
| — | Cycle skipping | соскок фазы (пропуск цикла) в FWI |
| — | Frequency continuation / multiscale FWI | многомасштабная FWI (частотное продолжение) |
| — | Diving wave | рефрагированная (ныряющая) волна |
| — | Adjoint source (back-propagated residual) | сопряжённый источник (обратно распространяемая невязка) |
| — | Sensitivity kernel | ядро чувствительности (функция чувствительности) |
| AWI | Adaptive waveform inversion | адаптивная волновая инверсия (AWI) |
| WRI | Wavefield reconstruction inversion | инверсия восстановления волнового поля (WRI) |
| WEMVA | Wave-equation migration velocity analysis | волновое уравнение: анализ скоростей (WEMVA) |
| — | FWI imaging (derivative image) | FWI-изображение (изображение по производной модели) |
| — | Parameter cross-talk | взаимное влияние параметров (перекрёстные помехи параметров) |
| — | FISTA | FISTA (быстрый итеративный пороговый алгоритм) |
