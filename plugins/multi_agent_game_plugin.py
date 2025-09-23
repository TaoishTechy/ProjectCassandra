# plugins/multi_agent_game_plugin.py
"""
Multi-Agent Game Theory Plugin - Strategic Interaction Modeling
Aligned with CASSANDRA-CHIMERA Strategic Ecosystem
"""

import numpy as np

class CassandraPlugin:
    """Enhanced plugin base class with strategic ecosystem alignment"""
    def __init__(self, config):
        self.config = config or {}
        self.enabled = True
        self.plugin_type = "Cognitive Core"
        self.strategic_pillars = ["Multi-Agent Game Theory", "Chaos Theory"]
        
    def initialize(self, core):
        self.core = core
        
    def process_decision_cycle(self, data):
        return data
        
    def get_metrics(self):
        return {'status': 'active', 'pillars': self.strategic_pillars}

class MultiAgentGamePlugin(CassandraPlugin):
    """B7: Advanced Multi-Agent Game Theory with Nash Equilibrium Analysis"""
    
    def __init__(self, plugin_config):
        super().__init__(plugin_config)
        self.game_history = []
        self.agent_models = {}
        self.equilibrium_cache = {}
        self.nash_threshold = plugin_config.get('nash_threshold', 0.01)
        
    def initialize(self, core_system):
        super().initialize(core_system)
        print("🎯 Multi-Agent Game Plugin - Strategic Interaction Modeling Activated")
        print(f"   Nash Equilibrium Threshold: {self.nash_threshold}")
        
    def process_decision_cycle(self, situational_data):
        """Analyze multi-agent strategic interactions"""
        game_analysis = self._analyze_strategic_interactions(situational_data)
        equilibrium_analysis = self._find_nash_equilibria(game_analysis)
        strategy_recommendations = self._generate_optimal_strategies(equilibrium_analysis)
        
        game_theory_data = {
            'game_analysis': game_analysis,
            'equilibrium_analysis': equilibrium_analysis,
            'strategy_recommendations': strategy_recommendations,
            'strategic_advantage': self._calculate_strategic_advantage(equilibrium_analysis),
            'interaction_complexity': self._calculate_interaction_complexity(game_analysis)
        }
        
        situational_data['game_theory_analysis'] = game_theory_data
        self.game_history.append(game_theory_data)
        
        return situational_data
    
    def _analyze_strategic_interactions(self, situational_data):
        """Analyze strategic interactions between multiple agents"""
        agents = situational_data.get('agents', {})
        payoff_matrix = self._construct_payoff_matrix(agents)
        
        return {
            'agents': list(agents.keys()),
            'payoff_matrix': payoff_matrix,
            'agent_count': len(agents),
            'strategy_space': self._calculate_strategy_space(payoff_matrix),
            'cooperation_potential': self._assess_cooperation_potential(agents)
        }
    
    def _construct_payoff_matrix(self, agents):
        """Construct payoff matrix based on agent capabilities and objectives"""
        agent_names = list(agents.keys())
        n_agents = len(agent_names)
        
        if n_agents == 0:
            return {}
            
        # Simplified payoff matrix construction
        payoff_matrix = {}
        
        for i, agent1 in enumerate(agent_names):
            agent1_data = agents[agent1]
            for j, agent2 in enumerate(agent_names):
                if i != j:
                    key = f"{agent1}_vs_{agent2}"
                    
                    # Calculate payoffs based on capabilities and objectives
                    payoff = self._calculate_pairwise_payoff(agent1_data, agent2_data)
                    payoff_matrix[key] = payoff
                    
        return payoff_matrix
    
    def _calculate_pairwise_payoff(self, agent1, agent2):
        """Calculate pairwise payoff between two agents"""
        capability_ratio = agent1.get('capability', 0.5) / (agent2.get('capability', 0.5) + 1e-10)
        objective_alignment = 1.0 - abs(agent1.get('objective', 0.5) - agent2.get('objective', 0.5))
        
        # Cooperation payoff (if objectives align)
        cooperation_payoff = min(1.0, capability_ratio * objective_alignment)
        
        # Conflict payoff (if objectives diverge)
        conflict_payoff = min(1.0, (1.0 - objective_alignment) * capability_ratio)
        
        return {
            'cooperation_payoff': cooperation_payoff,
            'conflict_payoff': conflict_payoff,
            'capability_ratio': capability_ratio,
            'objective_alignment': objective_alignment
        }
    
    def _calculate_strategy_space(self, payoff_matrix):
        """Calculate the size and complexity of the strategy space"""
        if not payoff_matrix:
            return 0
            
        # Count unique strategic interactions
        unique_interactions = len(payoff_matrix)
        
        # Estimate strategy space complexity
        complexity = min(1.0, unique_interactions / 10.0)
        
        return {
            'interaction_count': unique_interactions,
            'complexity_score': complexity,
            'strategic_options': unique_interactions * 2  # Cooperate/Defect for each
        }
    
    def _assess_cooperation_potential(self, agents):
        """Assess potential for cooperation among agents"""
        if len(agents) < 2:
            return 0.0
            
        objectives = [agent.get('objective', 0.5) for agent in agents.values()]
        objective_variance = np.var(objectives)
        
        # Lower variance = higher cooperation potential
        cooperation_potential = 1.0 / (1.0 + objective_variance * 10)
        return min(1.0, cooperation_potential)
    
    def _find_nash_equilibria(self, game_analysis):
        """Find Nash equilibria in the strategic game"""
        payoff_matrix = game_analysis.get('payoff_matrix', {})
        
        if not payoff_matrix:
            return {'equilibria_found': 0, 'stability': 0.0}
            
        # Simplified Nash equilibrium detection
        equilibria = []
        total_stability = 0.0
        
        for interaction, payoffs in payoff_matrix.items():
            # Basic equilibrium check
            coop_payoff = payoffs.get('cooperation_payoff', 0)
            conflict_payoff = payoffs.get('conflict_payoff', 0)
            
            # Equilibrium exists if no agent can unilaterally improve
            stability = abs(coop_payoff - conflict_payoff)
            if stability < self.nash_threshold:
                equilibria.append({
                    'interaction': interaction,
                    'stability': stability,
                    'type': 'mixed_strategy' if stability > 0 else 'pure_strategy'
                })
                
            total_stability += stability
            
        avg_stability = total_stability / len(payoff_matrix) if payoff_matrix else 0.0
        
        return {
            'equilibria_found': len(equilibria),
            'equilibria': equilibria,
            'average_stability': avg_stability,
            'game_stability': 1.0 - min(1.0, avg_stability)
        }
    
    def _generate_optimal_strategies(self, equilibrium_analysis):
        """Generate optimal strategies based on equilibrium analysis"""
        equilibria_count = equilibrium_analysis.get('equilibria_found', 0)
        game_stability = equilibrium_analysis.get('game_stability', 0.5)
        
        strategies = []
        
        if equilibria_count > 0:
            # Stable game - follow equilibrium strategies
            strategies.append({
                'strategy': 'Equilibrium Following',
                'confidence': game_stability,
                'description': 'Follow identified Nash equilibria for stable outcomes',
                'risk': 'low'
            })
        else:
            # Unstable game - more aggressive strategies needed
            strategies.append({
                'strategy': 'Strategic Innovation',
                'confidence': 0.7,
                'description': 'Create new strategic patterns to disrupt existing dynamics',
                'risk': 'medium'
            })
        
        # Add cooperation strategy if beneficial
        if game_stability > 0.6:
            strategies.append({
                'strategy': 'Cooperative Engagement',
                'confidence': game_stability * 0.8,
                'description': 'Seek cooperative solutions with aligned agents',
                'risk': 'low'
            })
        
        return strategies
    
    def _calculate_strategic_advantage(self, equilibrium_analysis):
        """Calculate strategic advantage based on equilibrium analysis"""
        equilibria_count = equilibrium_analysis.get('equilibria_found', 0)
        game_stability = equilibrium_analysis.get('game_stability', 0.5)
        
        # Advantage comes from understanding and leveraging equilibria
        advantage = (equilibria_count * 0.3 + game_stability * 0.7) / 1.0
        return min(1.0, advantage)
    
    def _calculate_interaction_complexity(self, game_analysis):
        """Calculate complexity of multi-agent interactions"""
        agent_count = game_analysis.get('agent_count', 0)
        strategy_complexity = game_analysis.get('strategy_space', {}).get('complexity_score', 0)
        
        # Complexity increases exponentially with agents
        interaction_complexity = min(1.0, (agent_count ** 2) / 100.0 + strategy_complexity)
        
        return {
            'complexity_score': interaction_complexity,
            'management_difficulty': interaction_complexity * 10,
            'coordination_requirements': interaction_complexity * 5
        }
    
    def get_metrics(self):
        if not self.game_history:
            return {'status': 'initializing', 'pillars': self.strategic_pillars}
            
        latest = self.game_history[-1]
        game_analysis = latest.get('game_analysis', {})
        equilibrium_analysis = latest.get('equilibrium_analysis', {})
        
        return {
            'games_analyzed': len(self.game_history),
            'current_agents': game_analysis.get('agent_count', 0),
            'nash_equilibria': equilibrium_analysis.get('equilibria_found', 0),
            'strategic_advantage': latest.get('strategic_advantage', 0),
            'interaction_complexity': latest.get('interaction_complexity', {}).get('complexity_score', 0),
            'state': 'game_analysis_active',
            'pillars': self.strategic_pillars
        }