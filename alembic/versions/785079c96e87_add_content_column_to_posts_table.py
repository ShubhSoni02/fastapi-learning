"""add content column to posts table

Revision ID: 785079c96e87
Revises: 1d844dde9e5c
Create Date: 2026-06-22 10:52:55.534640

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '785079c96e87'
down_revision: Union[str, Sequence[str], None] = '1d844dde9e5c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts', sa.Column('content', sa.String, nullable = False))


def downgrade() -> None:
    op.drop_column('posts', 'content')
