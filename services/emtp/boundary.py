class TenantBoundaryContract:
    """
    EMTP Module 2: Tenant Boundary Contract
    Defines the strict ownership enforcement rules.
    """
    
    SCOPES = ["GLOBAL", "TENANT", "ORGANIZATION", "DEPARTMENT", "TEAM", "USER"]
    
    @staticmethod
    def validate_boundary(resource_scope: str, request_scope: str) -> bool:
        """
        Validates if a request at 'request_scope' can access a resource at 'resource_scope'.
        Rules:
        - GLOBAL can access anything.
        - TENANT can access TENANT, ORG, DEPT, TEAM, USER within its tree.
        - Lower scopes cannot access higher scopes without explicit sharing.
        """
        if resource_scope not in TenantBoundaryContract.SCOPES or request_scope not in TenantBoundaryContract.SCOPES:
            raise ValueError("Invalid scope definition")
            
        scope_hierarchy = {scope: index for index, scope in enumerate(TenantBoundaryContract.SCOPES)}
        
        # A request from a higher or equal scope level is conceptually allowed to access lower scopes
        # (Assuming the specific ID checks out, which happens at the isolation layer)
        if scope_hierarchy[request_scope] <= scope_hierarchy[resource_scope]:
            return True
            
        return False
