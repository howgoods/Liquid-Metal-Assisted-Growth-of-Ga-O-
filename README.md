This project was done by TEMA, Department of Mechanical Engineering, University of Aveiro, Instituto de Engenharia de Sistemas e Computadores - Microssistemas e Nanotecnologia (Portugal), and Department of Physics and Astronomy, and was gratefully acknowledged by The Horizon Europe (HORIZON), HORIZON-MSCA-2023-PF-01, Grant101149632–GDSNL, project UID 00481 Centre for Mechanical Technology and Automation (TEMA), and project CarboNCT, 2022.03596.PTDC (DOI: 10.54499/2022.03596.PTDC).

This program consists of two main parts:

1. Excel format of Figure 2, 4-6 Data (fig2-xxx.xlsx, fig4-xxx.xlsx, fig5-xxx.xlsx, and fig6-xxx.xlsx)
2. Python code of Figure 7 and data analysis ("fig7-Shap-ML.py" and "Ga2O3_parameter.xlsx")

The current work is structured to present and analyze our findings sequentially: Figure 2 details the Raman and XRD results for Ga2O3 on SiC synthesized via liquid metallic gallium at varying temperatures (700°C, 800°C, 900°C). Figure 4 showcases Ga2O3 devices fabricated from nanosheets grown at 900°C with three different thicknesses, detailing the transfer and output characteristics and the derived maximum mobility values. Building on this, Figure 5 evaluates the photoresponse, including specific detectivity and responsivity values, for all three device configurations. Figure 6 presents a comprehensive statistical analysis using a machine learning model, utilizing data systematically extracted from diverse literature sources (responsivity, detectivity, photo-active area, illumination intensity, rise and delay times, and dark current). Finally, Figure 7 leverages a centralized dataset (Ga2O3_parameter.xlsx) and employs the SHAP method to identify key parameters limiting device performance, providing insights for future optimizations.

The Ga2O3_parameter is the raw data used for machine learning, and its values ​​are extracted from the corresponding literature.
Each Excel file corresponds to a sub-graph in each chart.
You can use Python "fig7-Shap-ML.py" to draw all Figure 7 with the raw data "Ga2O3_parameter.xslx".
