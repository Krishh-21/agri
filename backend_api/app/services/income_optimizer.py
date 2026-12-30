"""
Income optimization service for agricultural planning
"""
from typing import List, Dict
from app.services.ml_service import crop_service


class IncomeOptimizer:
    """Service for optimizing agricultural income"""
    
    def optimize_income(
        self,
        available_area: float,
        budget: float,
        crops_data: List[Dict]
    ) -> Dict:
        """
        Optimize income based on available area and budget
        
        Args:
            available_area: Total available area in acres
            budget: Available budget in USD
            crops_data: List of crop options with their data
        
        Returns:
            Optimization results with recommended crop distribution
        """
        if not crops_data:
            return {
                "error": "No crop data provided",
                "recommendations": []
            }
        
        # Calculate income per acre for each crop
        crop_ratings = []
        for crop in crops_data:
            income_per_acre = crop.get("expected_income", 0) / max(crop.get("area", 1), 1)
            cost_per_acre = crop.get("cost_per_acre", 0)
            profit_per_acre = income_per_acre - cost_per_acre
            
            crop_ratings.append({
                "crop_name": crop.get("crop_name", "unknown"),
                "income_per_acre": income_per_acre,
                "cost_per_acre": cost_per_acre,
                "profit_per_acre": profit_per_acre,
                "area": crop.get("area", 0),
                "confidence": crop.get("confidence_score", 0)
            })
        
        # Sort by profit per acre
        crop_ratings.sort(key=lambda x: x["profit_per_acre"], reverse=True)
        
        # Allocate area to maximize profit
        recommendations = []
        remaining_area = available_area
        total_cost = 0
        total_expected_income = 0
        
        for crop in crop_ratings:
            if remaining_area <= 0:
                break
            
            # Calculate optimal allocation
            max_area = min(crop["area"], remaining_area)
            cost_for_area = max_area * crop["cost_per_acre"]
            
            if total_cost + cost_for_area <= budget:
                recommendations.append({
                    "crop_name": crop["crop_name"],
                    "recommended_area": round(max_area, 2),
                    "expected_income": round(max_area * crop["income_per_acre"], 2),
                    "cost": round(cost_for_area, 2),
                    "profit": round(max_area * crop["profit_per_acre"], 2),
                    "confidence": crop["confidence"]
                })
                
                remaining_area -= max_area
                total_cost += cost_for_area
                total_expected_income += max_area * crop["income_per_acre"]
        
        return {
            "total_area_allocated": round(available_area - remaining_area, 2),
            "remaining_area": round(remaining_area, 2),
            "total_cost": round(total_cost, 2),
            "total_expected_income": round(total_expected_income, 2),
            "expected_profit": round(total_expected_income - total_cost, 2),
            "recommendations": recommendations,
            "budget_utilization": round((total_cost / budget * 100) if budget > 0 else 0, 2)
        }
    
    def compare_crops(self, crops_data: List[Dict]) -> Dict:
        """Compare multiple crop options"""
        comparison = []
        
        for crop in crops_data:
            area = crop.get("area", 1)
            income = crop.get("expected_income", 0)
            cost = crop.get("cost_per_acre", 0) * area
            
            comparison.append({
                "crop_name": crop.get("crop_name", "unknown"),
                "area": area,
                "expected_income": income,
                "cost": cost,
                "profit": income - cost,
                "roi": round(((income - cost) / cost * 100) if cost > 0 else 0, 2),
                "confidence": crop.get("confidence_score", 0)
            })
        
        # Sort by ROI
        comparison.sort(key=lambda x: x["roi"], reverse=True)
        
        return {
            "comparison": comparison,
            "best_crop": comparison[0] if comparison else None
        }


income_optimizer = IncomeOptimizer()



