from typing import Dict, List

class EnterpriseDependencyMap:
    """
    OMP Module 8: Enterprise Dependency Map
    Logical dependency graph for Root Cause Analysis and Impact Assessment.
    Strictly informational; imposes no runtime coupling.
    """
    
    # Adjacency list mapping component -> [components it depends on]
    DEPENDENCIES = {
        "Campaign Engine": ["Wallet Engine", "Enterprise Message Bus", "EIPR"],
        "Wallet Engine": [],
        "EIPR": ["PAL", "Enterprise Message Bus"],
        "PAL": [],
        "EEG": ["Enterprise Message Bus"],
        "EXP": ["Enterprise Message Bus"],
        "Enterprise Message Bus": [],
        "Authentication": []
    }
    
    @staticmethod
    def get_dependencies(component: str) -> List[str]:
        return EnterpriseDependencyMap.DEPENDENCIES.get(component, [])
        
    @staticmethod
    def calculate_impact(failed_component: str) -> List[str]:
        """
        Calculates which systems will be impacted if the given component fails.
        (Reverse dependency lookup).
        """
        impacted = []
        for comp, deps in EnterpriseDependencyMap.DEPENDENCIES.items():
            if failed_component in deps:
                impacted.append(comp)
        return impacted
