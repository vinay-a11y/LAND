"""Export all routers."""
from .auth import router as auth_router
from .agreements import router as agreement_router
from .projects import router as project_router
from .buildings import router as building_router
from .galas import router as gala_router
from .ownership import router as ownership_router
from .dashboard import router as dashboard_router

__all__ = [
    'auth_router',
    'agreement_router',
    'project_router',
    'building_router',
    'gala_router',
    'ownership_router',
    'dashboard_router'
]
