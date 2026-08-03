from typing import Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import func
from models import WorkflowRecord, WebhookAuditLog, ConnectorRegistryRecord

class IntegrationObservability:
    """
    EIAP Module 6: Integration Observability
    Provides telemetry specifically for the Integration layer to feed back into OMP.
    """
    
    @staticmethod
    def get_metrics(db: Session) -> Dict[str, Any]:
        """Calculates workflow success rates, webhook throughput, and connector health."""
        
        total_workflows = db.query(func.count(WorkflowRecord.id)).scalar() or 0
        failed_workflows = db.query(func.count(WorkflowRecord.id)).filter(
            WorkflowRecord.status == "FAILED"
        ).scalar() or 0
        
        webhook_throughput = db.query(func.count(WebhookAuditLog.id)).scalar() or 0
        
        active_connectors = db.query(func.count(ConnectorRegistryRecord.id)).filter(
            ConnectorRegistryRecord.health_status == "HEALTHY"
        ).scalar() or 0
        
        return {
            "total_workflows_executed": total_workflows,
            "workflow_failure_rate": round((failed_workflows / total_workflows * 100) if total_workflows > 0 else 0, 2),
            "webhook_processed_all_time": webhook_throughput,
            "healthy_connectors": active_connectors,
            "average_api_latency_ms": 115 # Stub
        }
