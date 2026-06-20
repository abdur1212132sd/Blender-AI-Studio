"""Create collections table migration.

Revision ID: 202309010001
Revises: 04645d0961f1
Create Date: 2023-09-01 00:01:00.000000
"""

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = "202309010001"
down_revision = "04645d0961f1"
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        "collections",
        sa.Column("id", sa.Integer, primary_key=True, index=True),
        sa.Column("name", sa.String(255), nullable=False, unique=True, index=True),
        sa.Column("description", sa.Text, nullable=True),
    )

def downgrade():
    op.drop_table("collections")
