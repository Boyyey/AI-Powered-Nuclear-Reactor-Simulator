import numpy as np

class NuclearMaterial:
    def __init__(self, name, density, composition):
        """
        Args:
            name (str): Material name
            density (float): g/cm³
            composition (dict): {element: weight_fraction}
        """
        self.name = name
        self.density = density
        self.composition = composition
        
    def __repr__(self):
        return f"{self.name} (ρ={self.density}g/cm³)"

class Fuel(NuclearMaterial):
    def __init__(self, enrichment=3.5):
        composition = {
            'U235': enrichment/100,
            'U238': 1 - enrichment/100,
            'O': 2.0  # UO2 fuel
        }
        super().__init__(
            name=f"UO2 ({enrichment}% enriched)",
            density=10.97,
            composition=composition
        )
        self.enrichment = enrichment

class Moderator(NuclearMaterial):
    MATERIALS = {
        'light_water': {'H1': 2, 'O16': 1},
        'heavy_water': {'D2': 2, 'O16': 1},
        'graphite': {'C12': 1}
    }
    
    def __init__(self, moderator_type='light_water'):
        comp = self.MATERIALS.get(moderator_type, self.MATERIALS['light_water'])
        super().__init__(
            name=f"{moderator_type.replace('_', ' ').title()}",
            density=1.0 if 'water' in moderator_type else 2.26,
            composition=comp
        )