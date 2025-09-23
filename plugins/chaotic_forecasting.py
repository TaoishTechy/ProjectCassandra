# plugins/chaotic_forecasting.py
"""
Chaotic Forecasting Plugin - Enhanced with Attractor Theory and Lyapunov Analysis
Aligned with CASSANDRA-CHIMERA Strategic Ecosystem
"""

import numpy as np
from scipy.integrate import odeint
from scipy.stats import linregress

class CassandraPlugin:
    """Enhanced plugin base class with strategic ecosystem alignment"""
    def __init__(self, config):
        self.config = config or {}
        self.enabled = True
        self.plugin_type = "Cognitive Core"
        self.strategic_pillars = ["Chaos Theory", "Entropy-Based Warfare"]
        
    def initialize(self, core):
        self.core = core
        self.chaotic_models = {}
        
    def process_decision_cycle(self, data):
        return data
        
    def get_metrics(self):
        return {'status': 'active', 'pillars': self.strategic_pillars}

class ChaoticForecastingPlugin(CassandraPlugin):
    """B6: Advanced Chaotic Systems Forecasting with Lyapunov Exponent Analysis"""
    
    def __init__(self, plugin_config):
        super().__init__(plugin_config)
        self.forecast_history = []
        self.attractor_library = {}
        self.lyapunov_history = []
        self.forecast_horizon = plugin_config.get('forecast_horizon', 50)
        
        # Initialize chaotic systems models
        self._initialize_chaotic_models()
        
    def initialize(self, core_system):
        super().initialize(core_system)
        print("🌀 Chaotic Forecasting Plugin - Advanced Attractor Modeling Activated")
        print(f"   Forecast Horizon: {self.forecast_horizon} steps")
        
    def _initialize_chaotic_models(self):
        """Initialize common chaotic systems for analysis"""
        self.chaotic_models = {
            'lorenz': self._lorenz_system,
            'rossler': self._rossler_system,
            'chua': self._chua_circuit,
            'logistic_map': self._logistic_map
        }
        
    def process_decision_cycle(self, situational_data):
        """Advanced chaotic analysis with multiple attractor models"""
        if 'time_series' in situational_data:
            time_series_data = situational_data['time_series']
            
            # Multi-model chaotic analysis
            chaotic_analysis = self._comprehensive_chaotic_analysis(time_series_data)
            stability_assessment = self._system_stability_analysis(chaotic_analysis)
            forecast_trajectories = self._generate_forecast_trajectories(time_series_data)
            
            pattern_analysis = {
                'chaotic_analysis': chaotic_analysis,
                'stability_assessment': stability_assessment,
                'forecast_trajectories': forecast_trajectories,
                'predictive_confidence': self._calculate_predictive_confidence(chaotic_analysis),
                'system_complexity': self._calculate_system_complexity(chaotic_analysis)
            }
            
            situational_data['chaotic_pattern_analysis'] = pattern_analysis
            self.forecast_history.append(pattern_analysis)
            
        return situational_data
    
    def _comprehensive_chaotic_analysis(self, time_series):
        """Perform comprehensive chaotic analysis using multiple methods"""
        if time_series.ndim == 1:
            time_series = time_series.reshape(-1, 1)
            
        analysis_results = {}
        
        # Lyapunov exponent calculation
        analysis_results['lyapunov_exponent'] = self._calculate_lyapunov_exponent(time_series)
        
        # Fractal dimension estimation
        analysis_results['correlation_dimension'] = self._estimate_correlation_dimension(time_series)
        
        # Entropy analysis
        analysis_results['approximate_entropy'] = self._calculate_approximate_entropy(time_series)
        
        # Attractor reconstruction
        analysis_results['attractor_properties'] = self._reconstruct_attractor(time_series)
        
        # Chaos detection
        analysis_results['is_chaotic'] = analysis_results['lyapunov_exponent'] > 0.001
        
        return analysis_results
    
    def _calculate_lyapunov_exponent(self, time_series, embedding_dim=3, tau=1):
        """Calculate the largest Lyapunov exponent using Rosenstein's algorithm"""
        n = len(time_series)
        
        # Simple implementation for demonstration
        # In practice, this would use proper state space reconstruction
        if n < 50:
            return 0.0  # Not enough data
            
        # Calculate divergence of nearby trajectories
        divergences = []
        for i in range(10, n-10):
            current_point = time_series[i]
            # Find nearest neighbor (simplified)
            distances = [np.linalg.norm(time_series[j] - current_point) 
                        for j in range(max(0, i-20), min(n, i+20)) if j != i]
            if distances:
                min_dist = min(distances)
                divergences.append(min_dist)
        
        if len(divergences) < 2:
            return 0.0
            
        # Fit exponential to divergences
        x = np.arange(len(divergences))
        y = np.log(np.array(divergences) + 1e-10)
        
        try:
            slope, _, _, _, _ = linregress(x, y)
            return max(0.0, slope)  # Return positive if chaotic
        except:
            return 0.0
    
    def _estimate_correlation_dimension(self, time_series, max_embedding=5):
        """Estimate correlation dimension for fractal analysis"""
        # Simplified implementation
        n = len(time_series)
        if n < 100:
            return 1.0  # Not enough data for reliable estimate
            
        # Basic fractal dimension estimation
        fluctuations = np.std(time_series)
        complexity = fluctuations / (1.0 + np.mean(np.abs(time_series)))
        
        # Normalize to reasonable range
        return min(3.0, 1.0 + complexity * 2.0)
    
    def _calculate_approximate_entropy(self, time_series, m=2, r=0.2):
        """Calculate approximate entropy for system complexity"""
        n = len(time_series)
        if n <= m + 1:
            return 0.0
            
        # Simplified ApEn calculation
        std_dev = np.std(time_series)
        if std_dev == 0:
            return 0.0
            
        r_val = r * std_dev
        
        # Count similar patterns (simplified)
        similar_patterns = 0
        total_patterns = n - m
        
        if total_patterns <= 0:
            return 0.0
            
        for i in range(total_patterns):
            pattern_i = time_series[i:i+m]
            for j in range(i+1, total_patterns):
                pattern_j = time_series[j:j+m]
                if np.max(np.abs(pattern_i - pattern_j)) <= r_val:
                    similar_patterns += 1
        
        apen = -np.log((similar_patterns + 1e-10) / (total_patterns * (total_patterns - 1)))
        return max(0.0, apen)
    
    def _reconstruct_attractor(self, time_series):
        """Reconstruct phase space attractor"""
        if len(time_series) < 20:
            return {'type': 'insufficient_data'}
            
        # Basic attractor properties
        mean_val = np.mean(time_series)
        std_val = np.std(time_series)
        volatility = std_val / (abs(mean_val) + 1e-10)
        
        return {
            'reconstruction_quality': min(0.95, 1.0 - volatility/10.0),
            'estimated_dimension': self._estimate_correlation_dimension(time_series),
            'volatility': volatility,
            'mean_reversion': abs(mean_val) / (std_val + 1e-10)
        }
    
    def _system_stability_analysis(self, chaotic_analysis):
        """Analyze system stability based on chaotic properties"""
        lyapunov = chaotic_analysis.get('lyapunov_exponent', 0)
        is_chaotic = chaotic_analysis.get('is_chaotic', False)
        complexity = chaotic_analysis.get('correlation_dimension', 1.0)
        
        stability_score = 1.0 / (1.0 + abs(lyapunov) * 10 + complexity * 0.1)
        
        return {
            'stability_score': stability_score,
            'predictability_horizon': 1.0 / (lyapunov + 1e-10) if lyapunov > 0.001 else 1000.0,
            'bifurcation_risk': lyapunov * 10,
            'resilience_metric': 1.0 - min(1.0, lyapunov * 5)
        }
    
    def _generate_forecast_trajectories(self, time_series, n_trajectories=5):
        """Generate multiple forecast trajectories with uncertainty quantification"""
        if len(time_series) < 10:
            return []
            
        forecasts = []
        base_trend = np.polyfit(np.arange(len(time_series)), time_series.flatten(), 1)[0]
        
        for i in range(n_trajectories):
            # Add chaotic variation to forecasts
            chaos_factor = np.random.normal(0, abs(base_trend) * 0.3)
            forecast = base_trend * (1 + chaos_factor)
            
            forecasts.append({
                'trajectory_id': i,
                'forecast_value': forecast,
                'uncertainty': abs(chaos_factor),
                'confidence': max(0.1, 1.0 - abs(chaos_factor))
            })
            
        return forecasts
    
    def _calculate_predictive_confidence(self, chaotic_analysis):
        """Calculate confidence in predictions based on chaotic properties"""
        lyapunov = chaotic_analysis.get('lyapunov_exponent', 0)
        stability = 1.0 / (1.0 + abs(lyapunov) * 100)
        return max(0.1, min(0.95, stability))
    
    def _calculate_system_complexity(self, chaotic_analysis):
        """Calculate overall system complexity"""
        lyapunov = chaotic_analysis.get('lyapunov_exponent', 0)
        dimension = chaotic_analysis.get('correlation_dimension', 1.0)
        entropy = chaotic_analysis.get('approximate_entropy', 0)
        
        return (abs(lyapunov) * 0.4 + dimension * 0.3 + entropy * 0.3) / 3.0
    
    # Chaotic system definitions
    def _lorenz_system(self, state, t, sigma=10, rho=28, beta=8/3):
        x, y, z = state
        dxdt = sigma * (y - x)
        dydt = x * (rho - z) - y
        dzdt = x * y - beta * z
        return [dxdt, dydt, dzdt]
    
    def _rossler_system(self, state, t, a=0.2, b=0.2, c=5.7):
        x, y, z = state
        dxdt = -y - z
        dydt = x + a * y
        dzdt = b + z * (x - c)
        return [dxdt, dydt, dzdt]
    
    def _chua_circuit(self, state, t, alpha=15.6, beta=28, m0=-1.143, m1=-0.714):
        x, y, z = state
        hx = m1 * x + 0.5 * (m0 - m1) * (abs(x + 1) - abs(x - 1))
        dxdt = alpha * (y - x - hx)
        dydt = x - y + z
        dzdt = -beta * y
        return [dxdt, dydt, dzdt]
    
    def _logistic_map(self, x, r=3.9):
        return r * x * (1 - x)
    
    def get_metrics(self):
        if not self.forecast_history:
            return {'status': 'initializing', 'pillars': self.strategic_pillars}
            
        latest = self.forecast_history[-1]
        chaotic_analysis = latest.get('chaotic_analysis', {})
        
        return {
            'forecasts_generated': len(self.forecast_history),
            'current_lyapunov_exponent': chaotic_analysis.get('lyapunov_exponent', 0),
            'system_complexity': latest.get('system_complexity', 0),
            'predictive_confidence': latest.get('predictive_confidence', 0),
            'chaotic_systems_tracked': len(self.chaotic_models),
            'state': 'chaotic_analysis_active',
            'pillars': self.strategic_pillars
        }