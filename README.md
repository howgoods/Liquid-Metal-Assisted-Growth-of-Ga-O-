This project was done by TEMA, Department of Mechanical Engineering, University of Aveiro, Instituto de Engenharia de Sistemas e Computadores - Microssistemas e Nanotecnologia (Portugal), and Department of Physics and Astronomy, and was gratefully acknowledged by The Horizon Europe (HORIZON), HORIZON-MSCA-2023-PF-01, Grant101149632–GDSNL, project UID 00481 Centre for Mechanical Technology and Automation (TEMA), and project CarboNCT, 2022.03596.PTDC (DOI: 10.54499/2022.03596.PTDC).

# Machine Learning–Guided Design of Self-Powered Photodetectors Based on Liquid-Metal-Grown Ga₂O₃ Nanosheets

Source data and analysis code for **Figures 1–8** and **Supporting Figures S1–S14**. The archive contains 11 Excel workbooks and one Python script. Use the tables below to locate each panel in the manuscript and Supporting Information (SI).

**[Master workbook](figS1-S3.xlsx)** · **[36 DOIs and 46 operating states](DOI_INDEX.md)** · [Main figures](#main-figures) · [Supporting figures](#supporting-figures) · [Run the Figure 3 script](#run-the-figure-3-script)

## Main contribution

**The study identifies when liquid gallium yields transferable β-Ga₂O₃ sheets and demonstrates zero-bias UV switching after transfer.** The substrate comparison separates two stages of growth. On SiC, β-phase diffraction peaks were already present at 700 °C, while the 900 °C sample supplied extended sheets suitable for transfer. On diamond, extended sheets were observed at 800 °C. The Si regions examined showed granular growth across the three temperatures.

Three sheets from the 900 °C SiC sample were transferred onto asymmetric Pt/Au contacts on SiO₂/Si. All three devices switched under 255 nm illumination at zero drain bias. Measurements at 20 V provide a comparison on the same devices.

**The literature analysis tests what a model learns beyond the applied bias.** With entire publications held out, gradient boosting using bias alone reached R² = 0.548 for log₁₀ responsivity, compared with 0.466 for the seven-input model. For specific detectivity, a learned correction reduced the mean absolute error of the shot-noise estimate from 1.736 to 0.863 decades. Ridge regression on reported log₁₀ responsivity alone reached 0.732 decades. These results provide benchmarks for completed detectors. Growth temperature, substrate and nanosheet thickness were outside the model inputs.

## Literature data and provenance

**Start with [figS1-S3.xlsx](figS1-S3.xlsx).** This is the master workbook for the literature compilation. It contains **all DOI-linked values extracted for this study**, the plotting data for Figures S1–S3, the publication splits and the corresponding predictions and errors.

| File and worksheet | Excel rows | Contents |
| --- | --- | --- |
| [figS1-S3.xlsx](figS1-S3.xlsx) · `Inputs` | 8–53 | 46 operating states from 36 publications. Each row has a DOI, manuscript reference number, device structure and eight numerical fields. |
| [Ga2O3-paramaters.xlsx](Ga2O3-paramaters.xlsx) · `ML_Final` | 2–47 | Standalone extract of the same 46 literature records. All DOIs, structures and eight numerical fields match the master workbook, including responsivity and specific detectivity. |
| [Ga2O3-paramaters.xlsx](Ga2O3-paramaters.xlsx) · `ML_Final` | 48–53 | Six additional rows marked `Our work`. Rows 48–50 cover Devices 1–3 at 0 V and rows 51–53 cover the same devices at 20 V. These rows appear in the main-text analysis and are excluded from Figures S1–S3. |

In `Inputs`, columns D–K hold signed bias (V), responsivity *R* (A W⁻¹), specific detectivity *D*\* (Jones), area *A* (cm²), irradiance *H* (µW cm⁻²), rise and fall times (ms), and the dark-current field *J* (A cm⁻² under the workbook convention). The extracted values retain the reporting conventions of their sources. Consult each linked publication for its wavelength, geometry and noise definition.

To trace a point, match `Source row` to the Excel row in `ML_Final`. A DOI can cover several operating states. For example, rows 4–6 share one DOI and record 2, 5 and 10 V. The [DOI index](DOI_INDEX.md) gives the exact row for each point, including the reordered points in Figure S1.

## Main figures

The nominal sheet thicknesses are approximately 100, 150 and 250 nm for Devices 1, 2 and 3, respectively. Microscopy images, diffraction patterns from electron microscopy and schematics are shown in the paper. The archive covers the numerical files listed below.

| Figure | Source file and worksheet | Panel contents and data selection |
| --- | --- | --- |
| **1** | [figS1-S3.xlsx](figS1-S3.xlsx) · `Inputs`, `LODO`, `Group5` and [Ga2O3-paramaters.xlsx](Ga2O3-paramaters.xlsx) · `ML_Final` | **Schematic** of the literature compilation, model fitting, validation and device measurements. The worksheet fields identify the data used at each stage. |
| **2a** | [fig2-ML-RD.xlsx](fig2-ML-RD.xlsx) · `Sheet1` | Responsivity. Use `R` on x and `Pred_R` on y. |
| **2b** | [fig2-ML-RD.xlsx](fig2-ML-RD.xlsx) · `Sheet1` | Specific detectivity. Use `D` on x and `Pred_D` on y. Both panels use logarithmic axes. `Source` separates 46 literature rows from six `This Work` rows. |
| **3a–c** | [fig3-Shap-ML.py](fig3-Shap-ML.py) with [Ga2O3-paramaters.xlsx](Ga2O3-paramaters.xlsx) · `ML_Final` | SHAP values for the log₁₀ *R* model. **a** violin, **b** mean absolute SHAP value, **c** heatmap across operating states. |
| **3d–f** | Same script and worksheet | SHAP values for the learned correction to log₁₀ *D*\*. **d** violin, **e** mean absolute SHAP value, **f** heatmap. |
| **4a–b** | **Schematic** | **a** Liquid-Ga-assisted growth on Si, SiC and diamond at 700, 800 and 900 °C. **b** PDMS-assisted transfer to Pt/Au contacts. |
| **5a–c** | [fig5-Raman.xlsx](fig5-Raman.xlsx) and [fig5-XRD.xlsx](fig5-XRD.xlsx) · both `Sheet1` | **700 °C, SiC.** **a** Raman columns `E:F`, **b** SEM image, **c** XRD columns `A:B`. |
| **5d–f** | Same two workbooks | **800 °C, SiC.** **d** Raman `C:D`, **e** SEM image, **f** XRD `A` and `C`. |
| **5g–i** | Same two workbooks | **900 °C, SiC.** **g** Raman `A:B`, **h** SEM image, **i** XRD `A` and `D`. |
| **6a–i** | **Images** and SI Table S4 | Rows follow Devices 1–3. **a, d, g** transferred sheets across the Pt/Au gap. **b, e, h** lattice images with FFT insets. **c, f, i** selected-area electron diffraction patterns. |
| **7a–c** | [fig7-Curve.xlsx](fig7-Curve.xlsx) | Output characteristics from `Output_100nm`, `Output_150nm` and `Output_250nm`, respectively. Drain current vs drain voltage at fixed gate voltages. |
| **7d–f** | [fig7-Curve.xlsx](fig7-Curve.xlsx) | Transfer characteristics from `Transfer_100nm`, `Transfer_150nm` and `Transfer_250nm`. Drain current vs gate voltage at fixed drain voltages. |
| **7g–i** | [fig7-Curve.xlsx](fig7-Curve.xlsx) | `Mobility_100nm`, `Mobility_150nm` and `Mobility_250nm` contain smoothed current, transconductance and derived field-effect mobility. `Extracted_Params` lists the parameters used for comparison. |
| **8a–b** | [fig8-Ga2O3_UV0V.xlsx](fig8-Ga2O3_UV0V.xlsx) · `Sheet1` | **0 V.** **a** Five UV switching cycles. **b** Normalized single-cycle view. Column A is time (s), B–D are currents (A) by thickness. The sampling interval is 5 ms. |
| **8c** | [Ga2O3-paramaters.xlsx](Ga2O3-paramaters.xlsx) · `ML_Final!D48:D53` and SI Table S5b | Responsivity bars for **both 0 and 20 V**. The six tabulated values match the plotted labels. |
| **8d–e** | [fig8-Ga2O3_UV20V.xlsx](fig8-Ga2O3_UV20V.xlsx) · `Sheet1` | **20 V.** **d** Five UV switching cycles. **e** Normalized single-cycle view. Same column layout as 8a–b, sampled every 10 ms. |
| **8f** | SI Table S5b and [Ga2O3-paramaters.xlsx](Ga2O3-paramaters.xlsx) · `ML_Final!E48:E53` | Specific detectivity bars for **both 0 and 20 V**. For Device 1 at 20 V, the plot and Table S5b give 2.1 × 10¹³ Jones, while cell `E51` gives 2.0 × 10¹³ Jones. |

**Reading Figure 5.** The Raman pairs follow the plotted peak profiles. Their intensities near 777 cm⁻¹ are approximately 370, 130 and 166 a.u. in panels a, d and g. The first column of each pair is Raman shift (cm⁻¹), including column E despite its `y5` header. The second is intensity. The archived spectra extend beyond the displayed 100–1000 cm⁻¹ range. The XRD workbook labels the three temperatures explicitly and uses `2Theta` in degrees.

## Supporting figures

| Figure | Source file and worksheet | Panel contents and data selection |
| --- | --- | --- |
| **S1a–b** | [figS1-S3.xlsx](figS1-S3.xlsx) · `figS1` | Rows 12–57. Column F supplies x for both panels. **a** Column H gives log₁₀ *R*. **b** Column J gives log₁₀ *D*\*. Rows 7–8 give group medians on the original scales and their logarithms. Horizontal jitter separates overlapping points. |
| **S2a–c** | [figS1-S3.xlsx](figS1-S3.xlsx) · `figS2` and `LODO` | Rows 12–57 of `figS2`. Use x/y columns **a** E/F for gradient boosting on *R*, **b** G/H for the analytical *D*\* baseline and **c** G/I for the corrected baseline. Each DOI was held out once. |
| **S3a–b** | [figS1-S3.xlsx](figS1-S3.xlsx) · `figS3`, `LODO` and `Group5` | **a** Seven *R* models in rows 8–14. **b** Six *D*\* models in rows 15–20. Columns E and F compare mean absolute error in log₁₀ units for the two splits. Columns G–J give R² and mean squared error. |
| **S4a–d** | **SEM images** | Ga₂O₃ on SiC at **a** 700 °C, **b** 800 °C and **c–d** 900 °C. |
| **S5a–f** | **SEM images** | **a–c** Si and **d–f** diamond. Each series follows 700, 800 and 900 °C. |
| **S6** | **AFM images and height profiles** | Topography and line profiles of transferred sheets from the 900 °C SiC growth. No separate profile table is included. |
| **S7** | **SEM and EDS images** | Diamond at 800 °C. Morphology, elemental maps and energy spectrum. |
| **S8** | **SEM and EDS images** | SiC at 900 °C. Morphology, elemental maps and energy spectrum. |
| **S9** | **Schematic** | Modulated 255 nm illumination and current acquisition. |
| **S10** | [fig7-Curve.xlsx](fig7-Curve.xlsx) · `Mobility_Comparison` | Column A gives gate voltage. B–D compare the three derived mobility curves at a drain voltage of 20 V. |
| **S11** | **Schematic** | Pt/Ga₂O₃/Au energy bands at equilibrium and under illumination at 0 and 20 V. |
| **S12a–c** | [figS12-Ga2O3_UV0V_MultiPower.xlsx](figS12-Ga2O3_UV0V_MultiPower.xlsx) · `Time_Current` and `Summary` | Zero-bias transients at 100, 200, 500, 800 and 1000 µW cm⁻². Column A gives time in seconds. **a** Device 1 in B–F, **b** Device 2 in G–K, **c** Device 3 in L–P. `Summary` gives rise and fall times in ms. |
| **S13a–f** | [figS13-Device_R_D_vs_Illumination.xlsx](figS13-Device_R_D_vs_Illumination.xlsx) · `All_Devices`, `Device1`, `Device2`, `Device3` | Ten irradiances per device, from 100 to 1000 µW cm⁻². Column D is irradiance. **a–c** plot *R* from E and **d–f** plot *D*\* from F, in device order. |
| **S14a–b** | [figS14.xlsx](figS14.xlsx) · `figS14` | **a** Relative *R* at ten settings, rows 8–17. **b** Relative fall time at five settings, rows 22–26. Column B gives irradiance. C–E hold the rounded labels from S13a–c and S12a–c, respectively. F–H give ratios to each device’s own value at 100 µW cm⁻². |

Use the sheet tabs for figure numbering. The internal labels “Fig1”, “Fig2” and “Fig3” in the master workbook correspond to S1, S2 and S3. The older “Figure S10” heading in `figS14.xlsx` refers to S14. The current Figure S10 is the mobility comparison.

## How to interpret the model results

| Analysis | Records | What the file contains |
| --- | --- | --- |
| Figure 2 | 52 | Archived fitted pairs. For log₁₀ *R* and log₁₀ *D*\* the fitted R² values are 0.946 and 0.896. The original cross-validation fold assignments are absent from this sheet. |
| Figure 3 | 52 | SHAP explanations of two fitted gradient-boosting models. All rows participate in fitting, including the six device states. |
| Figures S1–S3 | 46 | Literature records only. S1 shows reported values. S2 and S3 evaluate predictions with all rows from each publication kept together. |

**Figure 3 inputs.** The responsivity model uses signed bias, area and the base-10 logarithms of irradiance, dark-current density, rise time, fall time and the fall-to-rise time ratio. The detectivity correction uses the logarithmic baseline, log₁₀ dark-current density, log₁₀ irradiance and the same three timing descriptors.

**Detectivity baseline.** Under the density convention, the logarithmic shot-noise baseline is `b = log10(R_input / sqrt(2 * q * J))`, where *q* is the elementary charge. In Figure 2, the stored `log_D_base` uses `Pred_R`. The Figure 3 script and the grouped analysis in Figures S2–S3 use **reported** *R*. The residual model learns `log10(D*) − b`. Panels 3d–f explain that correction.

In `figS1-S3.xlsx`, `LODO` means leave one DOI out, also called leave-one-publication-out in the SI. `Group5` uses five folds grouped by DOI. Both tabs store predictions in rows 8–53 and absolute errors in rows 58–103. The model keys match `figS3`. The 20 zero-bias states come from 19 publications and the 26 nonzero-bias states from 17 other publications. These two groups therefore compare different sources.

## Run the Figure 3 script

[fig3-Shap-ML.py](fig3-Shap-ML.py) reads `ML_Final` from [Ga2O3-paramaters.xlsx](Ga2O3-paramaters.xlsx) and writes six 300 dpi PNG files. Keep the filename spelling and row order. The script identifies the last six rows by position.

1. Install the dependencies with `python -m pip install numpy pandas openpyxl matplotlib scikit-learn shap`.
2. The original script reads and writes in the `picture` folder under `BASE_DIR`. If the script and workbook are together in the repository root, replace the two directory assignments at the top of your local copy with the following lines.

   ```python
   BASE_DIR = os.path.dirname(os.path.abspath(__file__))
   SAVE_DIR = BASE_DIR
   ```

3. Run `python fig3-Shap-ML.py` from that folder. Assemble the output panels in the order below.

| Plot | Responsivity model | Detectivity residual model |
| --- | --- | --- |
| Violin | **3a** `fig3-SHAP-R-violin.png` | **3d** `fig3-SHAP-D-violin.png` |
| Mean absolute SHAP value | **3b** `fig3-SHAP-R-bar.png` | **3e** `fig3-SHAP-D-bar.png` |
| Feature-by-state heatmap | **3c** `fig3-SHAP-R-heatmap.png` | **3f** `fig3-SHAP-D-heatmap.png` |

The script produces the six individual plots. The final layout and panel labels are separate from the script outputs. The other figures are documented through their source tables or artwork. The stored predictions in `LODO` and `Group5` require refitting if model inputs change.

## Measurement notes

- **Figures 7 and S10.** The mobility columns reproduce the archived extraction. The gate dielectric thickness in `Extracted_Params` differs from the fabrication description. Quantitative mobility comparisons depend on resolving the gate capacitance.
- **Figure 8.** Follow the thickness headers in the time-series files. The first two traces appear in a different order in the figure legend. SI Tables S5a and S6 summarize repeated cycles within each device. For the 150 nm column, the stated plateau windows give 266.66 pA at 0 V and 133.65 µA at 20 V. Table S6 lists 260.34 pA and 130.48 µA, respectively.
- **Figures 8 and S12–S14.** The plotted *R* and *D*\* values are archived estimates. Absolute responsivity requires verified power at the device. Frequency-resolved detectivity also requires noise measurements. The S14 ratios describe changes within each series. The normalized fall-time curves nearly coincide. Device 3 is labeled 8 µm wide in the S12 data and 10 µm in S13. Retain the source-specific labels when comparing these series.

When reusing literature values, cite the original publications listed in the [DOI index](DOI_INDEX.md). When reusing the device data or code, cite the accompanying study and identify the repository revision.
