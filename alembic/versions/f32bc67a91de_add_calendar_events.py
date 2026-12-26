"""add calendar events

Revision ID: f32bc67a91de
Revises: ec6bd3a55566
Create Date: 2026-11-05 23:15:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
import sqlmodel


revision: str = "f32bc67a91de"
down_revision: Union[str, Sequence[str], None] = "ec6bd3a55566"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "calendarevent",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("event_date", sa.Date(), nullable=False),
        sa.Column("title", sqlmodel.sql.sqltypes.AutoString(), nullable=False),
        sa.Column("description", sqlmodel.sql.sqltypes.AutoString(), nullable=True),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_calendarevent_event_date", "calendarevent", ["event_date"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_calendarevent_event_date", table_name="calendarevent")
    op.drop_table("calendarevent")
