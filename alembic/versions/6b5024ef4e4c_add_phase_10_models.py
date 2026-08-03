"""add_phase_10_models

Revision ID: 6b5024ef4e4c
Revises: 8ed4345e9705
Create Date: 2026-07-29 11:25:28.952800

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6b5024ef4e4c'
down_revision: Union[str, Sequence[str], None] = '8ed4345e9705'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('user_wallets', sa.Column('reserved_balance_ngn', sa.Float(), nullable=False, server_default='0.0'))
    op.add_column('user_wallets', sa.Column('reserved_balance_usd', sa.Float(), nullable=False, server_default='0.0'))
    
    op.create_table('campaigns',
        sa.Column('id', sa.String(length=50), nullable=False),
        sa.Column('user_id', sa.String(length=50), nullable=False),
        sa.Column('service_type', sa.String(length=100), nullable=False),
        sa.Column('target_url', sa.String(length=500), nullable=False),
        sa.Column('status', sa.String(length=50), nullable=False, server_default='draft'),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    
    op.create_table('orders',
        sa.Column('id', sa.String(length=50), nullable=False),
        sa.Column('campaign_id', sa.String(length=50), nullable=False),
        sa.Column('provider_name', sa.String(length=100), nullable=False),
        sa.Column('service_id', sa.String(length=100), nullable=False),
        sa.Column('quantity', sa.Integer(), nullable=False),
        sa.Column('unit_cost', sa.Float(), nullable=False),
        sa.Column('total_cost', sa.Float(), nullable=False),
        sa.Column('provider_order_id', sa.String(length=100), nullable=True),
        sa.Column('status', sa.String(length=50), nullable=False, server_default='pending'),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.Column('updated_at', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(['campaign_id'], ['campaigns.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    
    op.create_table('execution_audits',
        sa.Column('id', sa.String(length=50), nullable=False),
        sa.Column('timestamp', sa.DateTime(), nullable=True),
        sa.Column('user_id', sa.String(length=50), nullable=False),
        sa.Column('wallet_id', sa.String(length=50), nullable=False),
        sa.Column('order_id', sa.String(length=50), nullable=True),
        sa.Column('campaign_id', sa.String(length=50), nullable=True),
        sa.Column('action', sa.String(length=100), nullable=False),
        sa.Column('provider', sa.String(length=100), nullable=True),
        sa.Column('request_payload', sa.JSON(), nullable=True),
        sa.Column('response_payload', sa.JSON(), nullable=True),
        sa.Column('balance_before', sa.Float(), nullable=True),
        sa.Column('reserved_amount', sa.Float(), nullable=True),
        sa.Column('balance_after', sa.Float(), nullable=True),
        sa.Column('execution_time_ms', sa.Float(), nullable=True),
        sa.Column('result_status', sa.String(length=50), nullable=False),
        sa.ForeignKeyConstraint(['campaign_id'], ['campaigns.id'], ),
        sa.ForeignKeyConstraint(['order_id'], ['orders.id'], ),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.ForeignKeyConstraint(['wallet_id'], ['user_wallets.wallet_id'], ),
        sa.PrimaryKeyConstraint('id')
    )

def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('execution_audits')
    op.drop_table('orders')
    op.drop_table('campaigns')
    op.drop_column('user_wallets', 'reserved_balance_usd')
    op.drop_column('user_wallets', 'reserved_balance_ngn')
