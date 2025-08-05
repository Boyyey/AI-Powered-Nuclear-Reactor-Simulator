import numpy as np
from scipy.sparse import diags
from .materials import Fuel, Moderator
from config import Config

class ReactorCore:
    def __init__(self, size=Config.CORE_SIZE, enrichment=Config.DEFAULT_ENRICHMENT):
        self.size = size
        self.fuel = Fuel(enrichment)
        self.moderator = Moderator()
        
        # Initialize core state
        self.flux = np.ones((size, size))
        self.temperature = np.full((size, size), 300)  # Kelvin
        self.control_rods = np.zeros((size, size))  # 0=fully out, 1=fully in
        
    def diffusion_step(self):
        """Solve one neutron diffusion time step"""
        D = Config.DIFFUSION_COEFFICIENT
        Σ_a = Config.ABSORPTION_XS
        νΣ_f = Config.FISSION_XS * (self.fuel.enrichment/3.5)
        
        # Apply control rod effects
        effective_xs = Σ_a + (Σ_a * 0.9 * self.control_rods)
        
        # Build diffusion operator
        diagonals = [
            -4*D + (νΣ_f - effective_xs).flatten(),
            *[D] * 4  # 4-connected neighbors
        ]
        offsets = [0, -1, 1, -self.size, self.size]
        
        A = diags(diagonals, offsets, shape=(self.size**2, self.size**2))
        b = self.flux.flatten()
        
        # Solve linear system
        self.flux = np.linalg.solve(A.toarray(), b).reshape(self.size, self.size)
        
        # Update temperature
        power_density = νΣ_f * self.flux
        self.temperature = 300 + (Config.MAX_TEMPERATURE-300) * (
            power_density / power_density.max()
        )
        
        return self.calculate_k_eff()
    
    def calculate_k_eff(self):
        """Calculate effective multiplication factor"""
        νΣ_f = Config.FISSION_XS * (self.fuel.enrichment/3.5)
        Σ_a = Config.ABSORPTION_XS
        return np.sum(νΣ_f * self.flux) / np.sum(Σ_a * self.flux)
    
    def insert_control_rod(self, x, y, insertion=1.0):
        """Insert control rod at position (x,y)"""
        self.control_rods[x,y] = np.clip(insertion, 0, 1)
    
    def emergency_shutdown(self):
        """Drop all control rods"""
        self.control_rods = np.ones((self.size, self.size))
        self.diffusion_step()