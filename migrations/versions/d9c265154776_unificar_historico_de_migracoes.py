"""unificar historico de migracoes

Revision ID: d9c265154776
Revises: 43c3e601df41, 7e1371ea7158
Create Date: 2026-12-02 17:29:55.181909

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'd9c265154776'
down_revision = ('43c3e601df41', '7e1371ea7158')
branch_labels = None
depends_on = None


def upgrade():
    pass


def downgrade():
    pass
