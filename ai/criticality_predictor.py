import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from joblib import dump, load
import os

class CriticalityPredictor:
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=100)
        self.scaler = StandardScaler()
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize with pre-trained weights or train dummy model"""
        if os.path.exists('ai/criticality_model.joblib'):
            self.model = load('ai/criticality_model.joblib')
            self.scaler = load('ai/scaler.joblib')
        else:
            self._train_dummy_model()
    
    def _train_dummy_model(self):
        """Train with synthetic data if no pre-trained exists"""
        np.random.seed(42)
        X = np.random.rand(100, 5)  # [enrichment, temp, rod_x, rod_y, insertion]
        y = 0.9 + 0.2*X[:,0] - 0.1*X[:,1] + 0.05*np.sin(X[:,2]*X[:,3]) - 0.3*X[:,4]
        
        self.scaler.fit(X)
        self.model.fit(self.scaler.transform(X), y)
        
        # Save for future use
        os.makedirs('ai', exist_ok=True)
        dump(self.model, 'ai/criticality_model.joblib')
        dump(self.scaler, 'ai/scaler.joblib')
    
    def predict(self, reactor_state):
        """Predict k-effective from reactor state"""
        features = np.array([
            reactor_state.fuel.enrichment,
            np.mean(reactor_state.temperature),
            np.argmax(reactor_state.control_rods.sum(axis=0)) / reactor_state.size,
            np.argmax(reactor_state.control_rods.sum(axis=1)) / reactor_state.size,
            reactor_state.control_rods.mean()
        ]).reshape(1, -1)
        
        return self.model.predict(self.scaler.transform(features))[0]