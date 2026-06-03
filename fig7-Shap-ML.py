import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import shap

from sklearn.ensemble import GradientBoostingRegressor

# ================= 1. 路径 =================
BASE_DIR = r"D:\PY_Project\Paper3"
SAVE_DIR = os.path.join(BASE_DIR, "picture")
os.makedirs(SAVE_DIR, exist_ok=True)

excel_path = os.path.join(SAVE_DIR, "Ga2O3_paramaters.xlsx")

# 单图输出
save_r_bar = os.path.join(SAVE_DIR, "fig7-SHAP_R_bar.png")
save_r_heatmap = os.path.join(SAVE_DIR, "fig7-SHAP_R_heatmap.png")
save_r_violin = os.path.join(SAVE_DIR, "fig7-SHAP_R_violin.png")

save_d_bar = os.path.join(SAVE_DIR, "fig7-SHAP_D_bar.png")
save_d_heatmap = os.path.join(SAVE_DIR, "fig7-SHAP_D_heatmap.png")
save_d_violin = os.path.join(SAVE_DIR, "fig7-SHAP_D_violin.png")

# ================= 2. 风格 =================
plt.rcParams["font.sans-serif"] = ["Arial"]
plt.rcParams["axes.linewidth"] = 2.5
plt.rcParams.update({"font.size": 18})

# ================= 3. 常数 =================
q = 1.602e-19
RANDOM_STATE = 0

# ================= 4. 全局可调参数 =================
TITLE_SIZE = 20
TICK_WIDTH = 2.2
TICK_LENGTH = 7

# ===== 不同图分别独立控制刻度大小 =====
# R 图
R_BAR_TICK_SIZE_X = 20
R_BAR_TICK_SIZE_Y = 20

R_HEATMAP_TICK_SIZE_X = 20
R_HEATMAP_TICK_SIZE_Y = 20

R_VIOLIN_TICK_SIZE_X = 20
R_VIOLIN_TICK_SIZE_Y = 20

# D 图
D_BAR_TICK_SIZE_X = 20
D_BAR_TICK_SIZE_Y = 20

D_HEATMAP_TICK_SIZE_X = 20
D_HEATMAP_TICK_SIZE_Y = 20

D_VIOLIN_TICK_SIZE_X = 20
D_VIOLIN_TICK_SIZE_Y = 20

# 坐标轴标题大小
BAR_LABEL_SIZE = 18
HEATMAP_LABEL_SIZE = 18
VIOLIN_LABEL_SIZE = 18

# ================= 5. 数据读取 =================
df_raw = pd.read_excel(excel_path, sheet_name="ML_Final")

df = pd.DataFrame()
df["Bias"] = pd.to_numeric(df_raw["Bias_V"], errors="coerce")
df["R"] = pd.to_numeric(df_raw["Responsivity_A_per_W"], errors="coerce")
df["D"] = pd.to_numeric(df_raw["Detectivity_Jones"], errors="coerce")
df["Area"] = pd.to_numeric(df_raw["Area_cm2"], errors="coerce")
df["Illum"] = pd.to_numeric(df_raw["Illumination_uW_cm2"], errors="coerce")
df["Dark"] = pd.to_numeric(df_raw["DarkCurrent_A_cm2"], errors="coerce")
df["Rise_Time_ms"] = pd.to_numeric(df_raw["Rise_Time_ms"], errors="coerce")
df["Decay_Time_ms"] = pd.to_numeric(df_raw["Decay_Time_ms"], errors="coerce")

df["Source"] = "Literature"
df.loc[df.index[-6:], "Source"] = "This Work"

# ================= 6. 特征工程 =================
df["log_Illum"] = np.log10(df["Illum"])
df["log_Dark"] = np.log10(df["Dark"])
df["log_I_dark_total"] = np.log10(df["Dark"] * df["Area"])
df["Inv_Illum"] = 1.0 / df["Illum"]
df["log_Bias_abs"] = np.log10(np.abs(df["Bias"]) + 1e-6)

df["log_Rise"] = np.log10(df["Rise_Time_ms"])
df["log_Decay"] = np.log10(df["Decay_Time_ms"])
df["log_Time_Sum"] = np.log10(df["Rise_Time_ms"] + df["Decay_Time_ms"])
df["log_Decay_Rise_Ratio"] = np.log10(df["Decay_Time_ms"] / df["Rise_Time_ms"])

df = df.replace([np.inf, -np.inf], np.nan).dropna().reset_index(drop=True)

df["log_R"] = np.log10(df["R"])
df["log_D"] = np.log10(df["D"])

# ================= 7. R 模型 =================
R_features = [
    "Bias", "Area", "log_Illum", "log_Dark",
    "log_Rise", "log_Decay", "log_Decay_Rise_Ratio"
]

X_R = df[R_features]
y_R = df["log_R"]

model_R = GradientBoostingRegressor(
    n_estimators=100,
    learning_rate=0.06,
    max_depth=2,
    subsample=0.80,
    min_samples_leaf=2,
    random_state=RANDOM_STATE
)
model_R.fit(X_R, y_R)

# ================= 8. D 模型 =================
I_dark = df["Dark"] * df["Area"]
D_base = df["R"] * np.sqrt(df["Area"]) / np.sqrt(2 * q * np.maximum(I_dark, 1e-30))
D_base = np.maximum(D_base, 1e-30)

df["log_D_base"] = np.log10(D_base)
df["D_residual_target"] = df["log_D"] - df["log_D_base"]

D_features = [
    "log_D_base", "log_Dark", "log_Illum",
    "log_Rise", "log_Decay", "log_Decay_Rise_Ratio"
]

X_D = df[D_features]
y_D_res = df["D_residual_target"]

model_D = GradientBoostingRegressor(
    n_estimators=100,
    learning_rate=0.06,
    max_depth=2,
    subsample=0.80,
    min_samples_leaf=2,
    random_state=RANDOM_STATE
)
model_D.fit(X_D, y_D_res)

# ================= 9. 绘图辅助函数 =================
def format_axis(ax, tick_size_x=14, tick_size_y=14, label_size=18, rotate_x=0):
    # X轴刻度
    for label in ax.get_xticklabels():
        label.set_fontsize(tick_size_x)
        label.set_fontweight("bold")
        label.set_fontname("Arial")
        label.set_rotation(rotate_x)

    # Y轴刻度
    for label in ax.get_yticklabels():
        label.set_fontsize(tick_size_y)
        label.set_fontweight("bold")
        label.set_fontname("Arial")

    ax.tick_params(
        axis="both",
        which="major",
        width=TICK_WIDTH,
        length=TICK_LENGTH
    )

    # 再次强制设置，防止 SHAP 覆盖
    plt.setp(ax.get_xticklabels(), fontsize=tick_size_x, fontweight="bold", fontname="Arial")
    plt.setp(ax.get_yticklabels(), fontsize=tick_size_y, fontweight="bold", fontname="Arial")

    # 坐标轴标题
    if ax.xaxis.label:
        ax.xaxis.label.set_size(label_size)
        ax.xaxis.label.set_fontweight("bold")
        ax.xaxis.label.set_fontname("Arial")

    if ax.yaxis.label:
        ax.yaxis.label.set_size(label_size)
        ax.yaxis.label.set_fontweight("bold")
        ax.yaxis.label.set_fontname("Arial")


def save_current_fig(save_path: str, width: float, height: float):
    fig = plt.gcf()
    fig.set_size_inches(width, height, forward=True)
    fig.savefig(save_path, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)

# ================= 10. SHAP for R =================
explainer_R = shap.TreeExplainer(model_R)
shap_values_R = explainer_R(X_R)

# ---- R Bar ----
shap.plots.bar(shap_values_R, show=False)
ax = plt.gca()
format_axis(
    ax,
    tick_size_x=R_BAR_TICK_SIZE_X,
    tick_size_y=R_BAR_TICK_SIZE_Y,
    label_size=BAR_LABEL_SIZE,
    rotate_x=0
)
plt.title("SHAP Bar Plot for Responsivity Model", fontsize=TITLE_SIZE, fontweight="bold", pad=20)
plt.tight_layout()
save_current_fig(save_r_bar, 11, 9)

# ---- R Heatmap ----
shap.plots.heatmap(shap_values_R, show=False, max_display=len(R_features))
ax = plt.gca()
format_axis(
    ax,
    tick_size_x=R_HEATMAP_TICK_SIZE_X,
    tick_size_y=R_HEATMAP_TICK_SIZE_Y,
    label_size=HEATMAP_LABEL_SIZE,
    rotate_x=0
)
plt.title("SHAP Heatmap for Responsivity Model", fontsize=TITLE_SIZE, fontweight="bold", pad=20)
plt.tight_layout()
save_current_fig(save_r_heatmap, 12, 9)

# ---- R Violin ----
shap.summary_plot(
    shap_values_R.values,
    X_R,
    plot_type="violin",
    show=False
)
ax = plt.gca()
format_axis(
    ax,
    tick_size_x=R_VIOLIN_TICK_SIZE_X,
    tick_size_y=R_VIOLIN_TICK_SIZE_Y,
    label_size=VIOLIN_LABEL_SIZE,
    rotate_x=0
)
plt.title("SHAP Violin Plot for Responsivity Model", fontsize=TITLE_SIZE, fontweight="bold", pad=20)
plt.tight_layout()
save_current_fig(save_r_violin, 11, 9)

# ================= 11. SHAP for D =================
explainer_D = shap.TreeExplainer(model_D)
shap_values_D = explainer_D(X_D)

# ---- D Bar ----
shap.plots.bar(shap_values_D, show=False)
ax = plt.gca()
format_axis(
    ax,
    tick_size_x=D_BAR_TICK_SIZE_X,
    tick_size_y=D_BAR_TICK_SIZE_Y,
    label_size=BAR_LABEL_SIZE,
    rotate_x=0
)
plt.title("SHAP Bar Plot for Detectivity Residual Model", fontsize=TITLE_SIZE, fontweight="bold", pad=20)
plt.tight_layout()
save_current_fig(save_d_bar, 11, 9)

# ---- D Heatmap ----
shap.plots.heatmap(shap_values_D, show=False, max_display=len(D_features))
ax = plt.gca()
format_axis(
    ax,
    tick_size_x=D_HEATMAP_TICK_SIZE_X,
    tick_size_y=D_HEATMAP_TICK_SIZE_Y,
    label_size=HEATMAP_LABEL_SIZE,
    rotate_x=0
)
plt.title("SHAP Heatmap for Detectivity Residual Model", fontsize=TITLE_SIZE, fontweight="bold", pad=20)
plt.tight_layout()
save_current_fig(save_d_heatmap, 12, 9)

# ---- D Violin ----
shap.summary_plot(
    shap_values_D.values,
    X_D,
    plot_type="violin",
    show=False
)
ax = plt.gca()
format_axis(
    ax,
    tick_size_x=D_VIOLIN_TICK_SIZE_X,
    tick_size_y=D_VIOLIN_TICK_SIZE_Y,
    label_size=VIOLIN_LABEL_SIZE,
    rotate_x=0
)
plt.title("SHAP Violin Plot for Detectivity Residual Model", fontsize=TITLE_SIZE, fontweight="bold", pad=20)
plt.tight_layout()
save_current_fig(save_d_violin, 11, 9)

# ================= 12. 输出 =================
print("===================================")
print("SHAP analysis finished.")
print("Responsivity:")
print("  ", save_r_violin)
print("  ", save_r_bar)
print("  ", save_r_heatmap)
print("Detectivity:")
print("  ", save_d_violin)
print("  ", save_d_bar)
print("  ", save_d_heatmap)
print("===================================")
print("✅ SHAP plots completed.")