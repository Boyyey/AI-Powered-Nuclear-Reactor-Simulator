import streamlit as st
from physics.reactor_core import ReactorCore
from ai.criticality_predictor import CriticalityPredictor
from visualization.core_visualizer import plot_core_heatmap, plot_3d_surface
from config import Config

# Initialize session state
if 'core' not in st.session_state:
    st.session_state.core = ReactorCore()
if 'predictor' not in st.session_state:
    st.session_state.predictor = CriticalityPredictor()

# App layout
st.set_page_config(layout="wide", page_title="Nuclear Reactor Simulator")
st.title("⚛️ AI-Powered Reactor Simulator")

# Sidebar controls
with st.sidebar:
    st.header("Reactor Controls")
    
    # Fuel configuration
    enrichment = st.slider(
        "Fuel Enrichment (%)",
        1.0, 20.0, Config.DEFAULT_ENRICHMENT,
        key="enrichment"
    )
    
    # Control rod positioning
    st.subheader("Control Rods")
    rod_x = st.slider("X Position", 0, Config.CORE_SIZE-1, Config.CORE_SIZE//2)
    rod_y = st.slider("Y Position", 0, Config.CORE_SIZE-1, Config.CORE_SIZE//2)
    insertion = st.slider("Insertion Fraction", 0.0, 1.0, 0.5)
    
    # Simulation controls
    if st.button("Run Simulation"):
        with st.spinner("Calculating neutron flux..."):
            st.session_state.core.fuel.enrichment = enrichment
            st.session_state.core.insert_control_rod(rod_x, rod_y, insertion)
            st.session_state.k_eff = st.session_state.core.diffusion_step()
            st.session_state.predicted_k = st.session_state.predictor.predict(
                st.session_state.core
            )
    
    if st.button("Emergency Shutdown"):
        st.session_state.core.emergency_shutdown()
        st.experimental_rerun()

# Main display
col1, col2 = st.columns(2)

with col1:
    st.subheader("Neutron Flux")
    if 'k_eff' in st.session_state:
        flux_fig = plot_3d_surface(
            st.session_state.core.flux,
            "Neutron Flux Distribution",
            Config.COLORMAP_FLUX
        )
        st.plotly_chart(flux_fig, use_container_width=True)
    else:
        st.info("Run simulation to see flux distribution")

with col2:
    st.subheader("Core Temperature")
    if 'k_eff' in st.session_state:
        temp_fig = plot_core_heatmap(
            st.session_state.core.temperature,
            "Temperature Distribution (K)",
            Config.COLORMAP_TEMP
        )
        st.plotly_chart(temp_fig, use_container_width=True)
    else:
        st.info("Run simulation to see temperature profile")

# Results dashboard
if 'k_eff' in st.session_state:
    st.subheader("Simulation Results")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Calculated k-eff", f"{st.session_state.k_eff:.4f}",
                 delta=None)
    with col2:
        st.metric("AI Predicted k-eff", f"{st.session_state.predicted_k:.4f}",
                 delta=f"{st.session_state.predicted_k - st.session_state.k_eff:.4f}")
    
    st.progress(st.session_state.core.control_rods.mean(),
               text="Control Rod Insertion Percentage")