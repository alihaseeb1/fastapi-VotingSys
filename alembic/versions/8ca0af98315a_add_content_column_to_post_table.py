"""add content column to post table

Revision ID: 8ca0af98315a
Revises: 07eb7f5a8bf3
Create Date: 2025-09-15 08:46:34.612507

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8ca0af98315a'
down_revision: Union[str, Sequence[str], None] = '07eb7f5a8bf3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts", sa.Column("content", sa.String(), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts", "content")
    pass
