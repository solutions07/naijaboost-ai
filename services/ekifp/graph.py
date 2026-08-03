from sqlalchemy.orm import Session
from models import KnowledgeGraphNode, KnowledgeGraphEdge
import uuid

class EnterpriseKnowledgeGraph:
    """
    EKIFP Module 5: Enterprise Knowledge Graph
    Maps the semantic relationships and dependencies between federated concepts.
    """
    
    @staticmethod
    def link_entities(db: Session, source_k_id: str, target_k_id: str, relationship: str) -> str:
        """Creates a semantic edge between two knowledge nodes."""
        edge_id = f"EDGE-{uuid.uuid4().hex[:8].upper()}"
        
        # In reality, this links Node IDs, but we mock linking Knowledge IDs directly for the schema pattern
        edge = KnowledgeGraphEdge(
            id=edge_id,
            source_node_id=source_k_id, # Assumes 1:1 mapping for demonstration
            target_node_id=target_k_id,
            relationship_type=relationship
        )
        
        try:
            db.add(edge)
            db.commit()
            return edge_id
        except Exception:
            db.rollback()
            raise
