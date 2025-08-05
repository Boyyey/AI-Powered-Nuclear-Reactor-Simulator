import plotly.graph_objects as go
import numpy as np
from config import Config

def plot_core_heatmap(data, title, colorscale):
    """Create 2D core heatmap visualization"""
    fig = go.Figure(go.Heatmap)(
        z=data,
        colorscale=colorscale,
        colorbar=dict(title=title)
    )
    
    fig.update_layout(
        title=title,
        xaxis_title='X Position',
        yaxis_title='Y Position',
        height=Config.PLOT_HEIGHT
    )
    return fig

def plot_3d_surface(data, title, colorscale):
    """Create 3D surface plot of core parameter"""
    x, y = np.meshgrid(np.arange(data.shape[1]), np.arange(data.shape[0]))
    
    fig = go.Figure(go.Surface)(
        x=x, y=y, z=data,
        colorscale=colorscale,
        colorbar=dict(title=title)
    )
    
    fig.update_layout(
        title=title,
        scene=dict(
            xaxis_title='X Position',
            yaxis_title='Y Position',
            zaxis_title='Intensity'
        ),
        height=Config.PLOT_HEIGHT 
    )
    return fig