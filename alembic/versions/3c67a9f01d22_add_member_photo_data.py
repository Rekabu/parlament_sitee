"""add member photo data

Revision ID: 3c67a9f01d22
Revises: fb243b779b53
Create Date: 2027-01-01 15:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "3c67a9f01d22"
down_revision: Union[str, Sequence[str], None] = "fb243b779b53"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("member", sa.Column("photo_data", sa.LargeBinary(), nullable=True))


def downgrade() -> None:
    op.drop_column("member", "photo_data")
