# ⚛️ AI-Powered Nuclear Reactor Simulator 🚀

A lightweight, pip-installable nuclear reactor simulator combining simplified physics with AI predictions. Perfect for educational purposes and reactor behavior visualization!

# 🌟 Features

### 🧠 AI/ML Integration

Criticality prediction using Random Forest regression

Synthetic data generation for model training

### ⚛️ Reactor Physics

Neutron diffusion approximation

Temperature feedback modeling

Control rod insertion effects

### 📊 Interactive Visualization

3D neutron flux visualization

Core temperature heatmaps

Real-time parameter monitoring

### 🛡️ Safety Systems

Emergency shutdown simulation

Automatic temperature regulation

Control rod position tracking

# 🛠️ Installation

## Clone the repository
```bash
git clone https://github.com/yourusername/nuclear-reactor-simulator.git
cd nuclear-reactor-simulator
``` 
##  Create and activate virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate    # Windows
```
## Install dependencies
```bash
pip install -r requirements.txt
```
## Install in development mode
```bash
pip install -e .
```
##  Run the Streamlit app
```bash
streamlit run reactor_simulator/app/main.py
```
```bash
# Or use the entry point
python run.py
```

# 📂 Project Structure

```text
AI-Powered_Nuclear_Reactor_Simulator/
├── reactor_simulator/          # Main package
│   ├── physics/                # Reactor physics engine
│   │   ├── reactor_core.py     # Core simulation logic
│   │   └── materials.py        # Fuel/moderator definitions
│   ├── ai/                     # AI components
│   │   ├── criticality_predictor.py  # k-eff prediction
│   │   └── control_optimizer.py      # RL for rod control
│   ├── visualization/          # Plotting tools
│   │   ├── core_visualizer.py  # 3D/2D visualizations
│   │   └── dashboard.py        # Metrics display
│   └── app/                    # User interface
│       └── main.py             # Streamlit application
├── requirements.txt            # Dependencies
└── run.py                      # Alternative entry point
```
# 🎮 Usage Guide

Configure Reactor Parameters ⚙️

Set fuel enrichment (1-20%)

Choose control rod positions

Adjust moderator type

# Run Simulation ▶️

Watch real-time neutron flux updates

Monitor core temperature

View calculated vs predicted k-effective

# Emergency Scenarios 🚨

Test shutdown procedures

Observe temperature spikes

Analyze flux suppression


# 🤖 AI Components
Module	Purpose	Algorithm
criticality_predictor.py	Predicts k-effective	Random Forest
control_optimizer.py	Optimizes rod positions	Reinforcement Learning

# 📝 License
MIT License - Free for academic and research use

 # 🙏 Acknowledgments
Streamlit team for the awesome UI framework

Plotly for interactive visualizations

Scikit-learn for ML tools

# 💡 Pro Tip:

For best performance, run the simulator in a maximized window to see all visualizations clearly!

