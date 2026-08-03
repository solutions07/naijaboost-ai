import uuid
from datetime import datetime
from sqlalchemy import Column, String, Float, DateTime, Enum, ForeignKey, CheckConstraint, Integer, JSON, Boolean
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(String(50), primary_key=True) # e.g. NB-000000001
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=True) # Can be null if Google OAuth used
    role = Column(String(50), default="customer")
    customer_id = Column(String(50), unique=True)
    audit_id = Column(String(50), unique=True)
    referral_code = Column(String(20), unique=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    wallet = relationship("Wallet", back_populates="user", uselist=False)

class Wallet(Base):
    __tablename__ = "user_wallets"
    
    wallet_id = Column(String(50), primary_key=True)
    user_id = Column(String(50), ForeignKey("users.id"), unique=True, nullable=False)
    balance_ngn = Column(Float, nullable=False, default=0.0)
    balance_usd = Column(Float, nullable=False, default=0.0)
    reserved_balance_ngn = Column(Float, nullable=False, default=0.0)
    reserved_balance_usd = Column(Float, nullable=False, default=0.0)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User", back_populates="wallet")
    transactions = relationship("WalletTransaction", back_populates="wallet")
    
    __table_args__ = (
        CheckConstraint('balance_ngn >= 0', name='check_balance_ngn_positive'),
        CheckConstraint('balance_usd >= 0', name='check_balance_usd_positive'),
        CheckConstraint('reserved_balance_ngn >= 0', name='check_res_balance_ngn_positive'),
        CheckConstraint('reserved_balance_usd >= 0', name='check_res_balance_usd_positive'),
    )

class WalletTransaction(Base):
    __tablename__ = "wallet_transactions"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    transaction_id = Column(String(100), unique=True, nullable=False) # e.g. Paystack ref
    wallet_id = Column(String(50), ForeignKey("user_wallets.wallet_id"), nullable=False)
    amount_ngn = Column(Float, nullable=False)
    amount_usd = Column(Float, nullable=False)
    exchange_rate = Column(Float, nullable=False)
    gateway = Column(String(50), nullable=False)
    type = Column(String(50), nullable=False) # deposit, deduction, refund
    status = Column(String(50), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    wallet = relationship("Wallet", back_populates="transactions")

class Campaign(Base):
    __tablename__ = "campaigns"
    
    id = Column(String(50), primary_key=True)
    user_id = Column(String(50), ForeignKey("users.id"), nullable=False)
    service_type = Column(String(100), nullable=False)
    target_url = Column(String(500), nullable=False)
    status = Column(String(50), nullable=False, default="draft")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Order(Base):
    __tablename__ = "orders"
    
    id = Column(String(50), primary_key=True)
    campaign_id = Column(String(50), ForeignKey("campaigns.id"), nullable=False)
    provider_name = Column(String(100), nullable=False)
    service_id = Column(String(100), nullable=False)
    quantity = Column(Integer, nullable=False)
    unit_cost = Column(Float, nullable=False)
    total_cost = Column(Float, nullable=False)
    provider_order_id = Column(String(100), nullable=True)
    status = Column(String(50), nullable=False, default="pending")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class ExecutionAudit(Base):
    __tablename__ = "execution_audits"
    
    id = Column(String(50), primary_key=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    user_id = Column(String(50), ForeignKey("users.id"), nullable=False)
    wallet_id = Column(String(50), ForeignKey("user_wallets.wallet_id"), nullable=False)
    order_id = Column(String(50), ForeignKey("orders.id"), nullable=True)
    campaign_id = Column(String(50), ForeignKey("campaigns.id"), nullable=True)
    action = Column(String(100), nullable=False)
    provider = Column(String(100), nullable=True)
    request_payload = Column(JSON, nullable=True)
    response_payload = Column(JSON, nullable=True)
    balance_before = Column(Float, nullable=True)
    reserved_amount = Column(Float, nullable=True)
    balance_after = Column(Float, nullable=True)
    execution_time_ms = Column(Float, nullable=True)
    result_status = Column(String(50), nullable=False)

class WebhookAudit(Base):
    __tablename__ = "webhook_audits"
    
    id = Column(String(50), primary_key=True)
    provider_name = Column(String(100), nullable=False)
    event_type = Column(String(100), nullable=False)
    provider_order_id = Column(String(100), nullable=True)
    internal_order_id = Column(String(50), ForeignKey("orders.id"), nullable=True)
    processing_result = Column(String(50), nullable=False) # e.g. success, duplicate, failed
    failure_reason = Column(String(500), nullable=True)
    raw_payload = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class RoutingDecisionRecord(Base):
    __tablename__ = "routing_decisions"
    
    id = Column(String(50), primary_key=True) # EIPR-XXXX
    campaign_id = Column(String(50), ForeignKey("campaigns.id"), nullable=False)
    customer_id = Column(String(50), nullable=True)
    selected_provider = Column(String(100), nullable=False)
    alternative_providers = Column(JSON, nullable=True) # List of alternative providers evaluated
    provider_scores = Column(JSON, nullable=True) # Dict of provider scores
    routing_policy = Column(String(50), nullable=False)
    expected_profit = Column(Float, nullable=False)
    decision_reason = Column(String(500), nullable=False)
    ai_used = Column(String(10), default="No") # Yes/No
    failover_used = Column(String(10), default="No") # Yes/No
    decision_time_ms = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class ActivityTimelineRecord(Base):
    __tablename__ = "activity_timeline"
    id = Column(String(50), primary_key=True)
    user_id = Column(String(50), ForeignKey('users.id'), nullable=False)
    campaign_id = Column(String(50), nullable=True)
    event_type = Column(String(50), nullable=False)
    human_readable_title = Column(String(255), nullable=False)
    human_readable_message = Column(String(1024), nullable=False)
    icon = Column(String(50), default="info")
    created_at = Column(DateTime, default=datetime.utcnow)

class CustomerNotificationPreference(Base):
    __tablename__ = "notification_preferences"
    user_id = Column(String(50), ForeignKey('users.id'), primary_key=True)
    email_enabled = Column(Boolean, default=True)
    sms_enabled = Column(Boolean, default=False)
    push_enabled = Column(Boolean, default=True)
    quiet_hours_start = Column(String(5), nullable=True) # e.g. "22:00"
    quiet_hours_end = Column(String(5), nullable=True)   # e.g. "08:00"
    language = Column(String(10), default="en")
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class HealthSnapshot(Base):
    __tablename__ = "health_snapshots"
    id = Column(String(50), primary_key=True)
    component_name = Column(String(100), nullable=False)
    status = Column(String(50), nullable=False) # ONLINE, DEGRADED, OFFLINE
    latency_ms = Column(Float, nullable=False)
    error_count = Column(Integer, default=0)
    throughput = Column(Float, default=0.0)
    timestamp = Column(DateTime, default=datetime.utcnow)

class EnterpriseAlert(Base):
    __tablename__ = "enterprise_alerts"
    id = Column(String(50), primary_key=True)
    severity = Column(String(20), nullable=False) # INFO, WARNING, CRITICAL
    source_component = Column(String(100), nullable=False)
    message = Column(String(1024), nullable=False)
    acknowledged = Column(Boolean, default=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

class OperationalEvent(Base):
    __tablename__ = "operational_events"
    id = Column(String(50), primary_key=True)
    event_type = Column(String(100), nullable=False)
    description = Column(String(1024), nullable=False)
    metadata_payload = Column(JSON, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)

class AIRecommendation(Base):
    __tablename__ = "ai_recommendations"
    id = Column(String(50), primary_key=True)
    recommendation_type = Column(String(100), nullable=False) # e.g., ProviderOptimization
    payload = Column(JSON, nullable=False)
    confidence_score = Column(Float, nullable=False)
    reasoning_summary = Column(String(2048), nullable=False)
    model_version = Column(String(100), nullable=False)
    status = Column(String(50), default="PENDING") # PENDING, ACCEPTED, REJECTED
    created_at = Column(DateTime, default=datetime.utcnow)

class DecisionLedgerRecord(Base):
    __tablename__ = "decision_ledger"
    id = Column(String(50), primary_key=True)
    recommendation_id = Column(String(50), ForeignKey('ai_recommendations.id'), nullable=False)
    human_decision = Column(String(50), nullable=False) # ACCEPTED, REJECTED
    final_outcome = Column(String(50), nullable=True)
    evidence_references = Column(JSON, nullable=True)
    policy_evaluation_result = Column(String(50), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

class AIFeedbackRecord(Base):
    __tablename__ = "ai_feedback"
    id = Column(String(50), primary_key=True)
    recommendation_id = Column(String(50), ForeignKey('ai_recommendations.id'), nullable=False)
    accuracy_score = Column(Float, nullable=True)
    business_impact = Column(String(500), nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)

class WorkflowRecord(Base):
    __tablename__ = "eiap_workflows"
    id = Column(String(50), primary_key=True)
    name = Column(String(100), nullable=False)
    status = Column(String(50), default="PENDING") # PENDING, RUNNING, COMPLETED, FAILED, RETRYING
    trigger_type = Column(String(50), nullable=False) # EVENT, SCHEDULED, MANUAL
    payload = Column(JSON, nullable=True)
    error_message = Column(String(2048), nullable=True)
    retry_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class WebhookAuditLog(Base):
    __tablename__ = "eiap_webhook_logs"
    id = Column(String(50), primary_key=True)
    direction = Column(String(10), nullable=False) # INBOUND, OUTBOUND
    endpoint = Column(String(255), nullable=False)
    payload = Column(JSON, nullable=True)
    response_status = Column(Integer, nullable=True)
    hmac_verified = Column(Boolean, default=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

class SLMRecord(Base):
    __tablename__ = "eprr_slm_records"
    id = Column(String(50), primary_key=True)
    service_name = Column(String(100), nullable=False)
    sli_name = Column(String(100), nullable=False)
    slo_target = Column(Float, nullable=False)
    actual_value = Column(Float, nullable=False)
    error_budget_remaining = Column(Float, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

class DisasterRecoveryAudit(Base):
    __tablename__ = "eprr_dr_audit"
    id = Column(String(50), primary_key=True)
    event_type = Column(String(50), nullable=False) # BACKUP, RESTORE, VALIDATION
    status = Column(String(50), nullable=False) # SUCCESS, FAILED
    initiated_by = Column(String(100), nullable=False)
    metadata_blob = Column(JSON, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)

class ChaosTestRecord(Base):
    __tablename__ = "eprr_chaos_tests"
    id = Column(String(50), primary_key=True)
    scenario = Column(String(100), nullable=False)
    components = Column(String(500), nullable=False)
    expected_behaviour = Column(String(1000), nullable=False)
    actual_behaviour = Column(String(1000), nullable=True)
    recovery_time_ms = Column(Integer, nullable=True)
    result = Column(String(50), default="PENDING") # PASS, FAIL, PENDING
    initiated_by = Column(String(100), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

class ReliabilityKnowledgeRecord(Base):
    __tablename__ = "eprr_knowledge_base"
    id = Column(String(50), primary_key=True)
    incident_id = Column(String(50), nullable=True)
    root_cause = Column(String(2048), nullable=False)
    impact = Column(String(2048), nullable=False)
    resolution = Column(String(2048), nullable=False)
    preventive_action = Column(String(2048), nullable=False)
    related_components = Column(String(500), nullable=False)
    recovery_procedure = Column(String(2048), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class ConfigRecord(Base):
    __tablename__ = "epgl_config_registry"
    id = Column(String(50), primary_key=True)
    key = Column(String(100), nullable=False)
    value = Column(String(2048), nullable=False)
    environment = Column(String(50), nullable=False) # dev, staging, prod
    version = Column(Integer, default=1)
    updated_by = Column(String(100), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

class FeatureFlag(Base):
    __tablename__ = "epgl_feature_flags"
    id = Column(String(50), primary_key=True)
    feature_name = Column(String(100), nullable=False)
    is_enabled = Column(Boolean, default=False)
    rollout_percentage = Column(Float, default=0.0)
    owner = Column(String(100), nullable=False)
    kill_switch_active = Column(Boolean, default=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

class ReleaseRecord(Base):
    __tablename__ = "epgl_releases"
    id = Column(String(50), primary_key=True)
    version_tag = Column(String(50), nullable=False)
    status = Column(String(50), nullable=False) # PENDING, APPROVED, DEPLOYED, ROLLED_BACK
    approved_by = Column(String(100), nullable=True)
    rollback_version = Column(String(50), nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)

class LifecycleAsset(Base):
    __tablename__ = "epgl_lifecycle_assets"
    id = Column(String(50), primary_key=True)
    asset_name = Column(String(100), nullable=False)
    asset_type = Column(String(50), nullable=False) # SERVICE, API, CONNECTOR, MODEL
    state = Column(String(50), nullable=False) # PROPOSED, DEVELOPMENT, ACTIVE, DEPRECATED, RETIRED
    owner = Column(String(100), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

class GovernanceAudit(Base):
    __tablename__ = "epgl_governance_audit"
    id = Column(String(50), primary_key=True)
    action_type = Column(String(100), nullable=False)
    entity_id = Column(String(100), nullable=False)
    performed_by = Column(String(100), nullable=False)
    details = Column(JSON, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)

class ECASRecord(Base):
    __tablename__ = "epgl_ecas_requests"
    id = Column(String(50), primary_key=True)
    business_justification = Column(String(2048), nullable=False)
    risk_level = Column(String(50), nullable=False) # LOW, MEDIUM, HIGH
    dependencies = Column(String(1024), nullable=True)
    rollout_plan = Column(String(2048), nullable=False)
    rollback_plan = Column(String(2048), nullable=False)
    status = Column(String(50), default="PENDING_APPROVAL") # APPROVED, REJECTED, IMPLEMENTED
    timestamp = Column(DateTime, default=datetime.utcnow)

class StandardRegistryRecord(Base):
    __tablename__ = "epgl_standards_registry"
    id = Column(String(50), primary_key=True)
    standard_type = Column(String(100), nullable=False) # CODING, SECURITY, ARCHITECTURE
    content = Column(String(4096), nullable=False)
    version = Column(String(50), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

class TenantRecord(Base):
    __tablename__ = "emtp_tenants"
    id = Column(String(50), primary_key=True)
    name = Column(String(100), nullable=False)
    status = Column(String(50), nullable=False) # ACTIVE, SUSPENDED, DECOMMISSIONED
    created_at = Column(DateTime, default=datetime.utcnow)

class OrganizationUnit(Base):
    __tablename__ = "emtp_org_units"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    parent_id = Column(String(50), ForeignKey("emtp_org_units.id"), nullable=True)
    name = Column(String(100), nullable=False)
    unit_type = Column(String(50), nullable=False) # ORG, DEPT, TEAM
    created_at = Column(DateTime, default=datetime.utcnow)

class TenantLicense(Base):
    __tablename__ = "emtp_licenses"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    plan_tier = Column(String(50), nullable=False) # BASIC, PRO, ENTERPRISE
    status = Column(String(50), nullable=False) # ACTIVE, EXPIRED
    expires_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class TenantAIPolicy(Base):
    __tablename__ = "emtp_ai_policies"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    preferred_provider = Column(String(50), nullable=True)
    allowed_models = Column(String(2048), nullable=True) # JSON list of models
    monthly_budget = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class TenantQuota(Base):
    __tablename__ = "emtp_quotas"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    resource_type = Column(String(50), nullable=False) # COMPUTE, STORAGE, API, AI_TOKEN
    hard_limit = Column(Float, nullable=False)
    soft_limit = Column(Float, nullable=False)
    current_usage = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)

class TenantMigrationAudit(Base):
    __tablename__ = "emtp_migration_audit"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    migration_type = Column(String(50), nullable=False) # EXPORT, IMPORT, BACKUP, RESTORE
    status = Column(String(50), nullable=False) # IN_PROGRESS, COMPLETED, FAILED
    details = Column(String(2048), nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)

class PublisherProfile(Base):
    __tablename__ = "eemp_publishers"
    id = Column(String(50), primary_key=True)
    name = Column(String(100), nullable=False)
    verification_status = Column(String(50), default="UNVERIFIED") # INTERNAL, CERTIFIED, VERIFIED, COMMUNITY
    reputation_score = Column(Float, default=100.0)
    created_at = Column(DateTime, default=datetime.utcnow)

class ExtensionRecord(Base):
    __tablename__ = "eemp_extensions"
    id = Column(String(50), primary_key=True)
    publisher_id = Column(String(50), ForeignKey("eemp_publishers.id"), nullable=False)
    name = Column(String(100), nullable=False)
    description = Column(String(1024), nullable=True)
    current_version = Column(String(50), nullable=False)
    status = Column(String(50), nullable=False) # ACTIVE, DEPRECATED, RETIRED
    created_at = Column(DateTime, default=datetime.utcnow)

class MarketplaceListing(Base):
    __tablename__ = "eemp_marketplace_listings"
    id = Column(String(50), primary_key=True)
    extension_id = Column(String(50), ForeignKey("eemp_extensions.id"), nullable=False)
    category = Column(String(50), nullable=False)
    price_tier = Column(String(50), default="FREE") # FREE, ONE_TIME, SUBSCRIPTION
    price_amount = Column(Float, default=0.0)
    average_rating = Column(Float, default=0.0)
    review_count = Column(Integer, default=0)
    install_count = Column(Integer, default=0)
    status = Column(String(50), nullable=False) # PENDING_REVIEW, PUBLISHED, DELISTED
    created_at = Column(DateTime, default=datetime.utcnow)

class ExtensionInstall(Base):
    __tablename__ = "eemp_extension_installs"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    extension_id = Column(String(50), ForeignKey("eemp_extensions.id"), nullable=False)
    version_installed = Column(String(50), nullable=False)
    status = Column(String(50), nullable=False) # INSTALLED, ACTIVATED, DISABLED, ERROR
    granted_permissions = Column(String(2048), nullable=True) # JSON list
    installed_at = Column(DateTime, default=datetime.utcnow)

class AgentRecord(Base):
    __tablename__ = "eaaop_agents"
    id = Column(String(50), primary_key=True)
    publisher_id = Column(String(50), nullable=True) # References publisher or INTERNAL
    name = Column(String(100), nullable=False)
    description = Column(String(1024), nullable=True)
    current_version = Column(String(50), nullable=False)
    status = Column(String(50), nullable=False) # DRAFT, ACTIVE, DEPRECATED, RETIRED
    created_at = Column(DateTime, default=datetime.utcnow)

class AgentMemory(Base):
    __tablename__ = "eaaop_agent_memory"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    agent_id = Column(String(50), ForeignKey("eaaop_agents.id"), nullable=False)
    session_id = Column(String(100), nullable=False)
    context_data = Column(String(4096), nullable=False) # JSON encoded context
    updated_at = Column(DateTime, default=datetime.utcnow)

class AgentAuditLog(Base):
    __tablename__ = "eaaop_audit_logs"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    agent_id = Column(String(50), ForeignKey("eaaop_agents.id"), nullable=False)
    action = Column(String(100), nullable=False)
    details = Column(String(2048), nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)

class ModelRegistry(Base):
    __tablename__ = "eaaop_models"
    id = Column(String(50), primary_key=True)
    provider_name = Column(String(50), nullable=False) # OPENAI, ANTHROPIC, LOCAL
    model_name = Column(String(100), nullable=False)
    status = Column(String(50), nullable=False) # ACTIVE, DEPRECATED
    cost_per_1k_tokens = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
class KnowledgeRegistry(Base):
    __tablename__ = "eaaop_knowledge"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    source_name = Column(String(100), nullable=False)
    classification = Column(String(50), nullable=False) # PUBLIC, INTERNAL, CONFIDENTIAL
    version = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.utcnow)

class KnowledgeRetrievalLog(Base):
    __tablename__ = "eaaop_knowledge_logs"
    id = Column(String(50), primary_key=True)
    agent_id = Column(String(50), ForeignKey("eaaop_agents.id"), nullable=False)
    knowledge_id = Column(String(50), ForeignKey("eaaop_knowledge.id"), nullable=False)
    confidence_score = Column(Float, nullable=False)
    policy_decision = Column(String(50), nullable=False) # ALLOWED, BLOCKED
    timestamp = Column(DateTime, default=datetime.utcnow)

class EnterpriseGoal(Base):
    __tablename__ = "eaiop_goals"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    name = Column(String(200), nullable=False)
    level = Column(String(50), nullable=False) # CORPORATE, DEPARTMENT, TEAM
    owner_id = Column(String(100), nullable=False)
    parent_goal_id = Column(String(50), ForeignKey("eaiop_goals.id"), nullable=True)
    status = Column(String(50), default="ACTIVE")
    created_at = Column(DateTime, default=datetime.utcnow)

class EnterpriseOKR(Base):
    __tablename__ = "eaiop_okrs"
    id = Column(String(50), primary_key=True)
    goal_id = Column(String(50), ForeignKey("eaiop_goals.id"), nullable=False)
    description = Column(String(500), nullable=False)
    target_value = Column(Float, nullable=False)
    current_value = Column(Float, default=0.0)
    metric_unit = Column(String(50), nullable=False)
    due_date = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow)

class OptimizationRecommendation(Base):
    __tablename__ = "eaiop_recommendations"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    title = Column(String(200), nullable=False)
    description = Column(String(1024), nullable=False)
    category = Column(String(50), nullable=False) # COST, PERFORMANCE, SECURITY
    confidence_score = Column(Float, nullable=False)
    status = Column(String(50), default="PENDING_SIMULATION")
    created_at = Column(DateTime, default=datetime.utcnow)

class SimulationLog(Base):
    __tablename__ = "eaiop_simulations"
    id = Column(String(50), primary_key=True)
    recommendation_id = Column(String(50), ForeignKey("eaiop_recommendations.id"), nullable=False)
    predicted_benefit_value = Column(Float, nullable=False)
    predicted_risk_score = Column(Float, nullable=False)
    is_reversible = Column(Boolean, nullable=False)
    final_decision = Column(String(50), nullable=False) # PROCEED, REJECT, REQUIRES_APPROVAL
    timestamp = Column(DateTime, default=datetime.utcnow)

class ApprovalGate(Base):
    __tablename__ = "eaiop_approvals"
    id = Column(String(50), primary_key=True)
    simulation_id = Column(String(50), ForeignKey("eaiop_simulations.id"), nullable=False)
    approver_role = Column(String(100), nullable=False)
    status = Column(String(50), default="PENDING") # PENDING, APPROVED, REJECTED
    resolved_at = Column(DateTime, nullable=True)

class DigitalTwinSnapshot(Base):
    __tablename__ = "eaiop_digital_twins"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    state_payload = Column(String(4096), nullable=False) # JSON encoded mock state
    timestamp = Column(DateTime, default=datetime.utcnow)

class OptimizationHistory(Base):
    __tablename__ = "eaiop_optimization_history"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    recommendation_id = Column(String(50), ForeignKey("eaiop_recommendations.id"), nullable=False)
    execution_status = Column(String(50), nullable=False) # SUCCESS, ROLLED_BACK
    actual_benefit_value = Column(Float, nullable=True)
    evaluated_at = Column(DateTime, nullable=True)

class SolutionTemplate(Base):
    __tablename__ = "eisf_templates"
    id = Column(String(50), primary_key=True)
    name = Column(String(200), nullable=False)
    target_industry = Column(String(100), nullable=False)
    base_version = Column(String(50), nullable=False)
    status = Column(String(50), default="DRAFT") # DRAFT, CERTIFIED, PUBLISHED
    created_at = Column(DateTime, default=datetime.utcnow)

class IndustryPack(Base):
    __tablename__ = "eisf_packs"
    id = Column(String(50), primary_key=True)
    template_id = Column(String(50), ForeignKey("eisf_templates.id"), nullable=False)
    configuration_payload = Column(String(4096), nullable=False) # JSON
    required_plugins = Column(String(1024), nullable=True) # JSON list
    required_agents = Column(String(1024), nullable=True) # JSON list
    created_at = Column(DateTime, default=datetime.utcnow)

class SolutionDeployment(Base):
    __tablename__ = "eisf_deployments"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    pack_id = Column(String(50), ForeignKey("eisf_packs.id"), nullable=False)
    environment = Column(String(50), nullable=False) # STAGING, PRODUCTION
    status = Column(String(50), default="PENDING") # DEPLOYING, ACTIVE, ROLLED_BACK
    deployed_at = Column(DateTime, default=datetime.utcnow)

class SolutionLicense(Base):
    __tablename__ = "eisf_licenses"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    pack_id = Column(String(50), ForeignKey("eisf_packs.id"), nullable=False)
    tier = Column(String(50), nullable=False) # BASIC, ENTERPRISE
    active = Column(Boolean, default=True)

class SuccessMetric(Base):
    __tablename__ = "eisf_success_metrics"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    deployment_id = Column(String(50), ForeignKey("eisf_deployments.id"), nullable=False)
    health_score = Column(Float, default=100.0)
    adoption_rate = Column(Float, default=0.0)
    measured_at = Column(DateTime, default=datetime.utcnow)

class SolutionLifecycleEvent(Base):
    __tablename__ = "eisf_lifecycle_events"
    id = Column(String(50), primary_key=True)
    template_id = Column(String(50), ForeignKey("eisf_templates.id"), nullable=False)
    stage = Column(String(50), nullable=False) # DRAFT, INTERNAL_REVIEW, CERTIFICATION, PILOT, GA, MAINTENANCE, DEPRECATION, RETIREMENT
    approved_by = Column(String(100), nullable=True)
    change_summary = Column(String(1024), nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)

class CustomerEnvironmentBlueprint(Base):
    __tablename__ = "eisf_environment_blueprints"
    id = Column(String(50), primary_key=True)
    tenant_id = Column(String(50), ForeignKey("emtp_tenants.id"), nullable=False)
    deployment_id = Column(String(50), ForeignKey("eisf_deployments.id"), nullable=False)
    inventory_payload = Column(String(8192), nullable=False) # Full JSON map of Modules, Extensions, Agents, Configs
    generated_at = Column(DateTime, default=datetime.utcnow)

class FederationPartner(Base):
    __tablename__ = "eifp_partners"
    id = Column(String(50), primary_key=True)
    name = Column(String(200), nullable=False)
    domain = Column(String(200), nullable=False)
    public_key = Column(String(2048), nullable=True)
    status = Column(String(50), default="ACTIVE") # ACTIVE, SUSPENDED, REVOKED
    registered_at = Column(DateTime, default=datetime.utcnow)

class FederationTrustRelationship(Base):
    __tablename__ = "eifp_trust_relationships"
    id = Column(String(50), primary_key=True)
    partner_id = Column(String(50), ForeignKey("eifp_partners.id"), nullable=False)
    direction = Column(String(50), nullable=False) # INBOUND, OUTBOUND, BIDIRECTIONAL
    expiration_date = Column(DateTime, nullable=True)
    established_at = Column(DateTime, default=datetime.utcnow)

class FederatedIdentityMap(Base):
    __tablename__ = "eifp_identity_maps"
    id = Column(String(50), primary_key=True)
    partner_id = Column(String(50), ForeignKey("eifp_partners.id"), nullable=False)
    external_role = Column(String(100), nullable=False)
    internal_proxy_role = Column(String(100), nullable=False)

class DataExchangeContract(Base):
    __tablename__ = "eifp_data_contracts"
    id = Column(String(50), primary_key=True)
    partner_id = Column(String(50), ForeignKey("eifp_partners.id"), nullable=False)
    schema_definition = Column(String(4096), nullable=False) # JSON schema
    requires_pii_scrubbing = Column(Boolean, default=True)

class CrossOrgEventLog(Base):
    __tablename__ = "eifp_event_logs"
    id = Column(String(50), primary_key=True)
    partner_id = Column(String(50), ForeignKey("eifp_partners.id"), nullable=False)
    event_type = Column(String(100), nullable=False)
    payload_hash = Column(String(256), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

class FederationTrustScore(Base):
    __tablename__ = "eifp_trust_scores"
    id = Column(String(50), primary_key=True)
    partner_id = Column(String(50), ForeignKey("eifp_partners.id"), nullable=False)
    score = Column(Float, default=100.0)
    trust_level = Column(String(50), default="HIGH") # HIGH, MEDIUM, LOW, CRITICAL
    suspension_reason = Column(String(500), nullable=True)
    evaluated_at = Column(DateTime, default=datetime.utcnow)

class FederationAgreement(Base):
    __tablename__ = "eifp_agreements"
    id = Column(String(50), primary_key=True)
    partner_id = Column(String(50), ForeignKey("eifp_partners.id"), nullable=False)
    agreement_type = Column(String(100), nullable=False) # DATA_SHARING, AI_COLLABORATION, SHARED_SERVICE
    version = Column(String(50), nullable=False)
    effective_date = Column(DateTime, nullable=False)
    expiration_date = Column(DateTime, nullable=True)
    status = Column(String(50), default="ACTIVE") # PENDING, ACTIVE, EXPIRED

class KnowledgeRegistry(Base):
    __tablename__ = "ekifp_registry"
    id = Column(String(50), primary_key=True)
    title = Column(String(500), nullable=False)
    owner_org_id = Column(String(50), nullable=False)
    classification = Column(String(50), default="CONFIDENTIAL") # PUBLIC, CONFIDENTIAL, RESTRICTED_FEDERATION
    status = Column(String(50), default="PUBLISHED") # DRAFT, REVIEW, PUBLISHED, ARCHIVED
    created_at = Column(DateTime, default=datetime.utcnow)

class KnowledgeVersion(Base):
    __tablename__ = "ekifp_versions"
    id = Column(String(50), primary_key=True)
    knowledge_id = Column(String(50), ForeignKey("ekifp_registry.id"), nullable=False)
    version_hash = Column(String(256), nullable=False)
    commit_message = Column(String(500), nullable=True)
    approved_by = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class KnowledgeGraphNode(Base):
    __tablename__ = "ekifp_graph_nodes"
    id = Column(String(50), primary_key=True)
    knowledge_id = Column(String(50), ForeignKey("ekifp_registry.id"), nullable=True)
    node_type = Column(String(50), nullable=False) # POLICY, FACT, ENTITY
    content_summary = Column(String(1024), nullable=True)

class KnowledgeGraphEdge(Base):
    __tablename__ = "ekifp_graph_edges"
    id = Column(String(50), primary_key=True)
    source_node_id = Column(String(50), ForeignKey("ekifp_graph_nodes.id"), nullable=False)
    target_node_id = Column(String(50), ForeignKey("ekifp_graph_nodes.id"), nullable=False)
    relationship_type = Column(String(100), nullable=False) # DEPENDS_ON, CONTRADICTS, SUPPORTS

class KnowledgeProvenance(Base):
    __tablename__ = "ekifp_provenance"
    id = Column(String(50), primary_key=True)
    knowledge_id = Column(String(50), ForeignKey("ekifp_registry.id"), nullable=False)
    source_citation = Column(String(1024), nullable=False)
    verification_status = Column(String(50), default="VERIFIED")
    confidence_level = Column(Float, default=1.0)

class KnowledgeQualityScore(Base):
    __tablename__ = "ekifp_quality_scores"
    id = Column(String(50), primary_key=True)
    knowledge_id = Column(String(50), ForeignKey("ekifp_registry.id"), nullable=False)
    quality_score = Column(Float, nullable=False)
    freshness_score = Column(Float, nullable=False)
    conflict_status = Column(String(50), default="CLEAR")
    evaluated_at = Column(DateTime, default=datetime.utcnow)

class KnowledgeExchangeContract(Base):
    __tablename__ = "ekifp_exchange_contracts"
    id = Column(String(50), primary_key=True)
    provider_org_id = Column(String(50), nullable=False)
    consumer_org_id = Column(String(50), nullable=False)
    knowledge_domain = Column(String(200), nullable=False)
    active = Column(Boolean, default=True)

class ExecutionWorkflow(Base):
    __tablename__ = "edoep_workflows"
    id = Column(String(50), primary_key=True)
    name = Column(String(200), nullable=False)
    status = Column(String(50), default="PENDING") # PENDING, RUNNING, SUSPENDED, COMPLETED, FAILED
    initiated_by = Column(String(100), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class ExecutionTask(Base):
    __tablename__ = "edoep_tasks"
    id = Column(String(50), primary_key=True)
    workflow_id = Column(String(50), ForeignKey("edoep_workflows.id"), nullable=False)
    assigned_entity = Column(String(100), nullable=True) # AI Agent ID or Human ID
    task_type = Column(String(50), nullable=False) # AI_TASK, HUMAN_TASK, SYSTEM_TASK
    status = Column(String(50), default="QUEUED")
    priority = Column(Integer, default=50)

class HumanApproval(Base):
    __tablename__ = "edoep_human_approvals"
    id = Column(String(50), primary_key=True)
    task_id = Column(String(50), ForeignKey("edoep_tasks.id"), nullable=False)
    approver_role = Column(String(100), nullable=False)
    decision = Column(String(50), default="PENDING") # PENDING, APPROVED, REJECTED
    escalated = Column(Boolean, default=False)

class ExecutionAuditLog(Base):
    __tablename__ = "edoep_audit_logs"
    id = Column(String(50), primary_key=True)
    workflow_id = Column(String(50), ForeignKey("edoep_workflows.id"), nullable=False)
    action = Column(String(200), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

class OperationalDecision(Base):
    __tablename__ = "edoep_operational_decisions"
    id = Column(String(50), primary_key=True)
    incident_id = Column(String(50), nullable=False)
    priority_level = Column(String(50), nullable=False) # LOW, MEDIUM, HIGH, CRITICAL
    executive_action = Column(String(500), nullable=False)
    resolution_status = Column(String(50), default="PENDING")

class AdaptiveWorkflowRevision(Base):
    __tablename__ = "edoep_adaptive_revisions"
    id = Column(String(50), primary_key=True)
    workflow_id = Column(String(50), ForeignKey("edoep_workflows.id"), nullable=False)
    capacity_impact = Column(Float, nullable=False)
    optimization_score = Column(Float, nullable=False)
    applied = Column(Boolean, default=False)

class StrategicObjective(Base):
    __tablename__ = "espvmp_strategic_objectives"
    id = Column(String(50), primary_key=True)
    name = Column(String(200), nullable=False)
    description = Column(String(1000), nullable=True)
    status = Column(String(50), default="ACTIVE") # ACTIVE, ARCHIVED

class Portfolio(Base):
    __tablename__ = "espvmp_portfolios"
    id = Column(String(50), primary_key=True)
    name = Column(String(200), nullable=False)
    budget_allocated = Column(Float, default=0.0)
    health_score = Column(Float, default=100.0)

class EnterpriseProject(Base):
    __tablename__ = "espvmp_projects"
    id = Column(String(50), primary_key=True)
    portfolio_id = Column(String(50), ForeignKey("espvmp_portfolios.id"), nullable=False)
    objective_id = Column(String(50), ForeignKey("espvmp_strategic_objectives.id"), nullable=False)
    name = Column(String(200), nullable=False)
    stage = Column(String(50), default="IDEATION") # IDEATION, DESIGN, BUILD, LAUNCH, REALIZATION

class InvestmentRequest(Base):
    __tablename__ = "espvmp_investment_requests"
    id = Column(String(50), primary_key=True)
    project_id = Column(String(50), ForeignKey("espvmp_projects.id"), nullable=False)
    requested_amount = Column(Float, nullable=False)
    roi_projection = Column(Float, nullable=False)
    status = Column(String(50), default="PENDING")

class StrategicInsight(Base):
    __tablename__ = "espvmp_strategic_insights"
    id = Column(String(50), primary_key=True)
    opportunity_score = Column(Float, nullable=False)
    strategy_drift_score = Column(Float, nullable=False)
    strategic_recommendation = Column(String(1000), nullable=False)
    executive_priority_level = Column(String(50), default="MEDIUM")

class BenefitAssurance(Base):
    __tablename__ = "espvmp_benefit_assurances"
    id = Column(String(50), primary_key=True)
    project_id = Column(String(50), ForeignKey("espvmp_projects.id"), nullable=False)
    expected_value = Column(Float, nullable=False)
    actual_value = Column(Float, default=0.0)
    value_variance = Column(Float, default=0.0)
    certification_status = Column(String(50), default="PENDING")

class ConnectorRegistryRecord(Base):
    __tablename__ = "eiap_connectors"
    id = Column(String(50), primary_key=True)
    name = Column(String(100), nullable=False)
    version = Column(String(20), nullable=False)
    status = Column(String(50), default="ACTIVE")
    auth_type = Column(String(50), nullable=False)
    health_status = Column(String(50), default="UNKNOWN")
    last_successful_sync = Column(DateTime, nullable=True)
    last_failure = Column(DateTime, nullable=True)
    owner = Column(String(100), nullable=False)
