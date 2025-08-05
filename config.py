class Config:
    # Reactor core defaults
    CORE_SIZE = 10
    DEFAULT_ENRICHMENT = 3.5  # %
    MAX_TEMPERATURE = 1500  # Kelvin
    
    # Simulation parameters
    DIFFUSION_COEFFICIENT = 1.0
    ABSORPTION_XS = 0.1  # Absorption cross-section
    FISSION_XS = 0.15  # Fission cross-section
    
    # Visualization
    COLORMAP_FLUX = 'plasma'
    COLORMAP_TEMP = 'thermal'
    PLOT_HEIGHT = 600