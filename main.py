import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Betriebspunkt Simulation", layout="centered")

st.title("Pumpen- und Rohrkennlinie")
st.markdown("Verändere die Parameter in der Seitenleiste, um zu sehen, wie sich der Betriebspunkt (Schnittpunkt) verschiebt.")

st.sidebar.header("Parameter anpassen")

pump_power = st.sidebar.slider("Pumpendrehzahl / Leistung (%)", min_value=50, max_value=120, value=100, step=5)
pipe_resistance = st.sidebar.slider("Rohrwiderstand (k-Faktor)", min_value=0.01, max_value=0.15, value=0.05, step=0.01)
h_stat = st.sidebar.slider("Statische Förderhöhe (m)", min_value=0.0, max_value=50.0, value=10.0, step=2.5)

Q = np.linspace(0, 100, 500)

H_max_base = 80  # Basis-Maximaldruck bei 100%
H_max = H_max_base * (pump_power / 100)**2
k_p = 0.008

H_pump = H_max - k_p * Q**2
H_pump[H_pump < 0] = np.nan

H_pipe = h_stat + pipe_resistance * Q**2

if H_max > h_stat:
    Q_betrieb = np.sqrt((H_max - h_stat) / (k_p + pipe_resistance))
    H_betrieb = h_stat + pipe_resistance * Q_betrieb**2
else:
    Q_betrieb = 0
    H_betrieb = h_stat

fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(Q, H_pump, label="Pumpenkennlinie", color="#1f77b4", linewidth=2.5)
ax.plot(Q, H_pipe, label="Rohrkennlinie", color="#ff7f0e", linewidth=2.5)

if H_max > h_stat:
    ax.plot(Q_betrieb, H_betrieb, 'ro', markersize=10, label=f"Betriebspunkt\n(Q = {Q_betrieb:.1f} m³/h, H = {H_betrieb:.1f} m)")
    ax.vlines(Q_betrieb, 0, H_betrieb, colors='red', linestyles='dashed', alpha=0.5)
    ax.hlines(H_betrieb, 0, Q_betrieb, colors='red', linestyles='dashed', alpha=0.5)
else:
    st.warning("Achtung: Die Pumpe ist zu schwach, um die statische Förderhöhe zu überwinden. Es fließt kein Wasser!")

ax.set_xlim(0, 100)
ax.set_ylim(0, 120)
ax.set_xlabel("Förderstrom Q (m³/h)", fontsize=12)
ax.set_ylabel("Förderhöhe H (m)", fontsize=12)
ax.set_title("Ermittlung des Betriebspunkts", fontsize=14, fontweight="bold")
ax.grid(True, linestyle="--", alpha=0.6)
ax.legend(fontsize=10)

st.pyplot(fig)