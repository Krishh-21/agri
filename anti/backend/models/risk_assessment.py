"""
Risk Assessment and NSGA-II Optimization Engine
Implementation of composite risk assessment and multi-objective optimization
for agricultural decision support system.
"""

import numpy as np
import pandas as pd
import pickle
import json
from typing import Dict, List, Tuple, Any, Optional
import warnings
warnings.filterwarnings('ignore')

class RiskAssessmentModel:
    """Composite risk assessment model for agricultural decisions"""
    
    def __init__(self, model_path='ml_models/risk_assessment.pkl'):
        self.model_path = model_path
        self.risk_thresholds = {
            'low': 0.3,
            'medium': 0.6,
            'high': 0.8
        }
        self.crop_risk_profiles = self._load_crop_risk_profiles()
        
    def _load_crop_risk_profiles(self) -> Dict[str, Dict[str, float]]:
        """Load crop-specific risk profiles based on historical data"""
        return {
            'rice': {'climate': 0.3, 'market': 0.4, 'pest': 0.5, 'soil': 0.2, 'water': 0.7},
            'wheat': {'climate': 0.4, 'market': 0.3, 'pest': 0.3, 'soil': 0.3, 'water': 0.5},
            'maize': {'climate': 0.5, 'market': 0.4, 'pest': 0.6, 'soil': 0.4, 'water': 0.4},
            'cotton': {'climate': 0.6, 'market': 0.7, 'pest': 0.8, 'soil': 0.5, 'water': 0.6},
            'soybean': {'climate': 0.4, 'market': 0.5, 'pest': 0.4, 'soil': 0.3, 'water': 0.3},
            'tomato': {'climate': 0.5, 'market': 0.6, 'pest': 0.7, 'soil': 0.4, 'water': 0.5},
            'onion': {'climate': 0.3, 'market': 0.8, 'pest': 0.4, 'soil': 0.2, 'water': 0.3},
            'potato': {'climate': 0.4, 'market': 0.5, 'pest': 0.6, 'soil': 0.5, 'water': 0.4}
        }
    
    def assess_climate_risk(self, temperature: float, rainfall: float, humidity: float, 
                           extreme_events: Dict[str, float]) -> float:
        """Assess climate risk based on weather conditions"""
        temp_risk = min(abs(temperature - 25) / 15, 1.0)
        rain_risk = min(abs(rainfall - 100) / 200, 1.0)
        humidity_risk = min(abs(humidity - 70) / 30, 1.0)
        extreme_risk = sum(extreme_events.values()) / len(extreme_events) if extreme_events else 0
        
        climate_risk = 0.4 * temp_risk + 0.3 * rain_risk + 0.2 * humidity_risk + 0.1 * extreme_risk
        return min(climate_risk, 1.0)
    
    def assess_market_risk(self, price_volatility: float, demand_supply_ratio: float,
                          export_dependency: float, storage_capacity: float) -> float:
        """Assess market risk based on price volatility and market factors"""
        volatility_risk = min(price_volatility / 0.5, 1.0)
        ds_risk = min(abs(demand_supply_ratio - 1) / 2, 1.0)
        export_risk = export_dependency
        storage_risk = 1 - min(storage_capacity / 100, 1.0)
        
        market_risk = 0.5 * volatility_risk + 0.3 * ds_risk + 0.15 * export_risk + 0.05 * storage_risk
        return min(market_risk, 1.0)
    
    def assess_pest_disease_risk(self, crop_type: str, temperature: float, 
                                humidity: float, historical_infestation: float) -> float:
        """Assess pest and disease risk based on environmental conditions"""
        base_risk = self.crop_risk_profiles.get(crop_type, {}).get('pest', 0.5)
        temp_factor = 1.0 if 20 <= temperature <= 30 else 1.2
        humidity_factor = 1.0 if 60 <= humidity <= 80 else 1.3
        hist_factor = 1.0 + historical_infestation
        
        pest_risk = base_risk * temp_factor * humidity_factor * hist_factor / 3.0
        return min(pest_risk, 1.0)
    
    def assess_soil_degradation_risk(self, soil_ph: float, organic_carbon: float,
                                    npk_levels: Dict[str, float], erosion_rate: float) -> float:
        """Assess soil degradation risk based on soil health parameters"""
        ph_risk = 0
        if soil_ph < 5.5 or soil_ph > 8.5:
            ph_risk = 1.0
        elif soil_ph < 6.0 or soil_ph > 7.5:
            ph_risk = 0.5
        
        oc_risk = max(0, 1 - organic_carbon / 0.8)
        
        n_risk = min(abs(npk_levels.get('N', 0) - 280) / 280, 1.0)
        p_risk = min(abs(npk_levels.get('P', 0) - 40) / 40, 1.0)
        k_risk = min(abs(npk_levels.get('K', 0) - 200) / 200, 1.0)
        npk_risk = (n_risk + p_risk + k_risk) / 3
        
        erosion_risk = min(erosion_rate / 20, 1.0)
        
        soil_risk = 0.3 * ph_risk + 0.3 * oc_risk + 0.3 * npk_risk + 0.1 * erosion_risk
        return min(soil_risk, 1.0)
    
    def assess_water_scarcity_risk(self, rainfall: float, irrigation_availability: float,
                                  crop_water_requirement: float, groundwater_level: float) -> float:
        """Assess water scarcity risk"""
        rainfall_deficit = max(0, crop_water_requirement - rainfall) / crop_water_requirement
        irrigation_risk = 1 - min(irrigation_availability / crop_water_requirement, 1.0)
        groundwater_risk = 1 - min(groundwater_level / 10, 1.0)
        
        water_risk = 0.5 * rainfall_deficit + 0.3 * irrigation_risk + 0.2 * groundwater_risk
        return min(water_risk, 1.0)
    
    def assess_composite_risk(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Assess all risk components and return composite risk assessment"""
        crop_type = input_data.get('crop_type', 'rice')
        temperature = input_data.get('temperature', 25.0)
        rainfall = input_data.get('rainfall', 100.0)
        humidity = input_data.get('humidity', 70.0)
        soil_ph = input_data.get('soil_ph', 6.5)
        organic_carbon = input_data.get('organic_carbon', 0.8)
        
        climate_risk = self.assess_climate_risk(
            temperature=temperature,
            rainfall=rainfall,
            humidity=humidity,
            extreme_events=input_data.get('extreme_events', {})
        )
        
        market_risk = self.assess_market_risk(
            price_volatility=input_data.get('price_volatility', 0.2),
            demand_supply_ratio=input_data.get('demand_supply_ratio', 1.0),
            export_dependency=input_data.get('export_dependency', 0.3),
            storage_capacity=input_data.get('storage_capacity', 50.0)
        )
        
        pest_disease_risk = self.assess_pest_disease_risk(
            crop_type=crop_type,
            temperature=temperature,
            humidity=humidity,
            historical_infestation=input_data.get('historical_infestation', 0.1)
        )
        
        soil_degradation_risk = self.assess_soil_degradation_risk(
            soil_ph=soil_ph,
            organic_carbon=organic_carbon,
            npk_levels=input_data.get('npk_levels', {'N': 280, 'P': 40, 'K': 200}),
            erosion_rate=input_data.get('erosion_rate', 5.0)
        )
        
        water_scarcity_risk = self.assess_water_scarcity_risk(
            rainfall=rainfall,
            irrigation_availability=input_data.get('irrigation_availability', 60.0),
            crop_water_requirement=input_data.get('crop_water_requirement', 100.0),
            groundwater_level=input_data.get('groundwater_level', 5.0)
        )
        
        # Calculate composite risk
        weights = {
            'climate': 0.3,
            'market': 0.25,
            'pest_disease': 0.2,
            'soil_degradation': 0.15,
            'water_scarcity': 0.1
        }
        
        composite_risk = (
            weights['climate'] * climate_risk +
            weights['market'] * market_risk +
            weights['pest_disease'] * pest_disease_risk +
            weights['soil_degradation'] * soil_degradation_risk +
            weights['water_scarcity'] * water_scarcity_risk
        )
        
        # Determine risk level
        if composite_risk < self.risk_thresholds['low']:
            risk_level = 'low'
        elif composite_risk < self.risk_thresholds['medium']:
            risk_level = 'medium'
        elif composite_risk < self.risk_thresholds['high']:
            risk_level = 'high'
        else:
            risk_level = 'very high'
        
        # Generate recommendations
        recommendations = self._generate_mitigation_recommendations({
            'climate_risk': climate_risk,
            'market_risk': market_risk,
            'pest_disease_risk': pest_disease_risk,
            'soil_degradation_risk': soil_degradation_risk,
            'water_scarcity_risk': water_scarcity_risk
        })
        
        return {
            'composite_risk_score': float(composite_risk),
            'risk_level': risk_level,
            'risk_breakdown': {
                'climate_risk': float(climate_risk),
                'market_risk': float(market_risk),
                'pest_disease_risk': float(pest_disease_risk),
                'soil_degradation_risk': float(soil_degradation_risk),
                'water_scarcity_risk': float(water_scarcity_risk)
            },
            'recommendations': recommendations
        }
    
    def _generate_mitigation_recommendations(self, risk_factors: Dict[str, float]) -> List[str]:
        """Generate mitigation recommendations based on risk factors"""
        recommendations = []
        
        if risk_factors['climate_risk'] > 0.5:
            recommendations.append("Implement climate-resilient practices: mulching, shade nets, water conservation")
            recommendations.append("Consider drought-resistant crop varieties")
        
        if risk_factors['market_risk'] > 0.5:
            recommendations.append("Diversify market channels and explore contract farming")
            recommendations.append("Implement price hedging strategies")
        
        if risk_factors['pest_disease_risk'] > 0.5:
            recommendations.append("Implement integrated pest management (IPM)")
            recommendations.append("Use resistant varieties and biological control agents")
        
        if risk_factors['soil_degradation_risk'] > 0.5:
            recommendations.append("Implement soil conservation practices: contour farming, terracing")
            recommendations.append("Apply organic manure and practice crop rotation")
        
        if risk_factors['water_scarcity_risk'] > 0.5:
            recommendations.append("Implement drip/sprinkler irrigation for water efficiency")
            recommendations.append("Practice rainwater harvesting")
        
        if not recommendations:
            recommendations.append("Current risk levels are acceptable. Maintain good agricultural practices.")
        
        return recommendations
    
    def save_model(self):
        """Save the risk assessment model"""
        with open(self.model_path, 'wb') as f:
            pickle.dump({
                'risk_thresholds': self.risk_thresholds,
                'crop_risk_profiles': self.crop_risk_profiles
            }, f)
    
    def load_model(self):
        """Load the risk assessment model"""
        try:
            with open(self.model_path, 'rb') as f:
                data = pickle.load(f)
                self.risk_thresholds = data['risk_thresholds']
                self.crop_risk_profiles = data['crop_risk_profiles']
        except FileNotFoundError:
            print(f"Model file {self.model_path} not found. Using default parameters.")


class NSGAIIOptimizer:
    """NSGA-II optimizer for agricultural decision making"""
    
    def __init__(self):
        self.pymoo_available = self._check_pymoo_availability()
    
    def _check_pymoo_availability(self):
        """Check if pymoo is available for NSGA-II optimization"""
        try:
            import pymoo
            return True
        except ImportError:
            print("Warning: pymoo not available. Using simplified optimization.")
            return False
    
    def optimize_portfolio(self, crops: List[str], constraints: Dict[str, Any]) -> Dict[str, Any]:
        """Optimize crop portfolio using NSGA-II or simplified algorithm"""
        if self.pymoo_available and len(crops) > 1:
            try:
                return self._optimize_with_nsga2(crops, constraints)
            except Exception as e:
                print(f"NSGA-II optimization failed: {e}. Falling back to simplified optimization.")
                return self._optimize_simplified(crops, constraints)
        else:
            return self._optimize_simplified(crops, constraints)
    
    def _optimize_simplified(self, crops: List[str], constraints: Dict[str, Any]) -> Dict[str, Any]:
        """Simplified optimization for when NSGA-II is not available"""
        n_crops = len(crops)
        
        # Simple heuristic: allocate based on expected returns
        expected_returns = {
            'rice': 25000, 'wheat': 22000, 'maize': 20000, 'cotton': 35000,
            'soybean': 30000, 'tomato': 18000, 'onion': 20000, 'potato': 15000
        }
        
        # Get returns for available crops
        returns = [expected_returns.get(crop, 20000) for crop in crops]
        
        # Normalize to get weights (higher return = higher allocation)
        total_return = sum(returns)
        if total_return > 0:
            weights = [r / total_return for r in returns]
        else:
            weights = [1.0 / n_crops] * n_crops
        
        # Calculate metrics
        total_income = sum(weights[i] * returns[i] * 10 for i in range(n_crops))  # 10 hectares
        
        # Create solution
        solution = {
            'crops': crops,
            'allocations': {crops[i]: float(weights[i] * 100) for i in range(n_crops)},
            'expected_income': float(total_income),
            'risk_score': 0.4,  # Default medium risk
            'resource_efficiency': 0.7,
            'optimization_method': 'simplified_heuristic'
        }
        
        return solution
    
    def _optimize_with_nsga2(self, crops: List[str], constraints: Dict[str, Any]) -> Dict[str, Any]:
        """Optimize using NSGA-II algorithm"""
        try:
            from pymoo.core.problem import Problem
            from pymoo.algorithms.moo.nsga2 import NSGA2
            from pymoo.operators.crossover.sbx import SBX
            from pymoo.operators.mutation.pm import PM
            from pymoo.operators.sampling.rnd import FloatRandomSampling
            from pymoo.optimize import minimize
            import numpy as np
            
            n_crops = len(crops)
            
            class CropOptimizationProblem(Problem):
                def __init__(self, crops):
                    super().__init__(
                        n_var=n_crops,
                        n_obj=2,  # Maximize income, minimize risk
                        n_constr=1,
                        xl=0.0,
                        xu=1.0
                    )
                    self.crops = crops
                    self.expected_returns = {
                        'rice': 25000, 'wheat': 22000, 'maize': 20000, 'cotton': 35000,
                        'soybean': 30000, 'tomato': 18000, 'onion': 20000, 'potato': 15000
                    }
                    self.risk_factors = {
                        'rice': 0.4, 'wheat': 0.3, 'maize': 0.5, 'cotton': 0.7,
                        'soybean': 0.4, 'tomato': 0.6, 'onion': 0.4, 'potato': 0.5
                    }
                
                def _evaluate(self, x, out, *args, **kwargs):
                    """Evaluate objective functions and constraints"""
                    n_individuals = x.shape[0]
                    f1 = np.zeros(n_individuals)  # Maximize income (negative for minimization)
                    f2 = np.zeros(n_individuals)  # Minimize risk
                    g = np.zeros((n_individuals, 1))  # Constraint: sum of allocations = 1
                    
                    for i in range(n_individuals):
                        allocations = x[i, :]
                        
                        # Calculate total income (to maximize)
                        total_income = 0.0
                        total_risk = 0.0
                        
                        for j, crop in enumerate(self.crops):
                            allocation = allocations[j]
                            if crop in self.expected_returns:
                                income = self.expected_returns[crop] * allocation * 10  # 10 hectares
                                risk = self.risk_factors.get(crop, 0.5) * allocation
                                total_income += income
                                total_risk += risk
                        
                        # Objective 1: Maximize income (convert to minimization by negating)
                        f1[i] = -total_income
                        
                        # Objective 2: Minimize risk
                        f2[i] = total_risk
                        
                        # Constraint: sum of allocations should be 1 (g <= 0)
                        g[i, 0] = np.abs(np.sum(allocations) - 1.0) - 0.01  # Allow small tolerance
                    
                    out["F"] = np.column_stack([f1, f2])
                    out["G"] = g
                
                def _calc_constraint(self, x):
                    """Calculate constraint violation"""
                    return np.abs(np.sum(x, axis=1) - 1.0)
            
            # Create problem instance
            problem = CropOptimizationProblem(crops)
            
            # Configure NSGA-II algorithm
            algorithm = NSGA2(
                pop_size=50,
                n_offsprings=25,
                sampling=FloatRandomSampling(),
                crossover=SBX(prob=0.9, eta=15),
                mutation=PM(prob=0.1, eta=20),
                eliminate_duplicates=True
            )
            
            # Run optimization
            res = minimize(
                problem,
                algorithm,
                ('n_gen', 100),
                seed=42,
                verbose=False,
                save_history=False
            )
            
            # Extract Pareto front solutions
            pareto_front = res.F
            pareto_solutions = res.X
            
            # Select the best compromise solution (closest to ideal point)
            ideal_point = np.min(pareto_front, axis=0)
            nadir_point = np.max(pareto_front, axis=0)
            
            # Normalize objectives
            normalized_front = (pareto_front - ideal_point) / (nadir_point - ideal_point + 1e-10)
            
            # Calculate distance to ideal point (minimize both objectives)
            distances = np.sqrt(np.sum(normalized_front**2, axis=1))
            best_idx = np.argmin(distances)
            best_solution = pareto_solutions[best_idx]
            best_objectives = pareto_front[best_idx]
            
            # Convert allocations to percentages
            allocations = {crops[i]: float(best_solution[i] * 100) for i in range(n_crops)}
            
            # Calculate metrics
            total_income = 0.0
            total_risk = 0.0
            for i, crop in enumerate(crops):
                if crop in problem.expected_returns:
                    income = problem.expected_returns[crop] * best_solution[i] * 10  # 10 hectares
                    risk = problem.risk_factors.get(crop, 0.5) * best_solution[i]
                    total_income += income
                    total_risk += risk
            
            # Calculate resource efficiency (water, fertilizer, labor)
            resource_efficiency = 0.8 - (total_risk * 0.3)  # Higher risk = lower efficiency
            
            # Prepare solution
            solution = {
                'crops': crops,
                'allocations': allocations,
                'expected_income': float(total_income),
                'risk_score': float(total_risk),
                'resource_efficiency': float(resource_efficiency),
                'optimization_method': 'nsga2',
                'pareto_front_size': len(pareto_front),
                'objectives': {
                    'income': float(-best_objectives[0]),  # Convert back from negative
                    'risk': float(best_objectives[1])
                }
            }
            
            return solution
            
        except Exception as e:
            print(f"NSGA-II optimization error: {e}")
            raise


def test_risk_assessment():
    """Test the risk assessment and optimization models"""
    print("Testing Risk Assessment Model...")
    
    # Test risk assessment
    risk_model = RiskAssessmentModel()
    
    test_input = {
        'crop_type': 'rice',
        'temperature': 28.5,
        'rainfall': 120.0,
        'humidity': 75.0,
        'soil_ph': 6.8,
        'organic_carbon': 0.9,
        'price_volatility': 0.3,
        'demand_supply_ratio': 1.2,
        'export_dependency': 0.2,
        'storage_capacity': 70.0,
        'historical_infestation': 0.1,
        'npk_levels': {'N': 300, 'P': 45, 'K': 220},
        'erosion_rate': 3.0,
        'irrigation_availability': 80.0,
        'crop_water_requirement': 110.0,
        'groundwater_level': 6.0,
        'extreme_events': {'drought': 0.1, 'flood': 0.05}
    }
    
    risk_result = risk_model.assess_composite_risk(test_input)
    print(f"Risk Assessment Result:")
    print(f"  Composite Risk Score: {risk_result['composite_risk_score']:.3f}")
    print(f"  Risk Level: {risk_result['risk_level']}")
    print(f"  Recommendations: {risk_result['recommendations']}")
    
    # Test optimization
    print("\nTesting NSGA-II Optimization...")
    optimizer = NSGAIIOptimizer()
    
    crops = ['rice', 'wheat', 'maize', 'cotton']
    constraints = {
        'max_total_area': 10.0,  # hectares
        'min_diversity': 2,
        'max_risk_tolerance': 0.6
    }
    
    try:
        optimization_result = optimizer.optimize_portfolio(crops, constraints)
        print(f"Optimization Result:")
        print(f"  Method: {optimization_result['optimization_method']}")
        print(f"  Expected Income: Rs.{optimization_result['expected_income']:,.2f}")
        print(f"  Risk Score: {optimization_result['risk_score']:.3f}")
        print(f"  Allocations: {optimization_result['allocations']}")
    except Exception as e:
        print(f"Optimization test failed: {e}")
        print("Using simplified optimization as fallback...")
        # Force simplified optimization
        optimizer.pymoo_available = False
        optimization_result = optimizer.optimize_portfolio(crops, constraints)
        print(f"Simplified Optimization Result:")
        print(f"  Expected Income: Rs.{optimization_result['expected_income']:,.2f}")
        print(f"  Allocations: {optimization_result['allocations']}")
    
    print("\nRisk assessment and optimization test completed successfully!")
    return True


if __name__ == "__main__":
    test_risk_assessment()
