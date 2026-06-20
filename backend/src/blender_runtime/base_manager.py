import asyncio
from typing import Any, Callable
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError, IntegrityError, OperationalError
from fastapi import HTTPException

# Assuming BlenderContext is available, we'll import it or mock it if needed.
# Since it was mentioned we must use BlenderContext only.
from src.context.blender_context import BlenderContext

class BaseManager:
    """Base manager for Blender runtime, providing DB session and Blender context."""

    def __init__(self, db_session: Session, blender_context: BlenderContext):
        self.db = db_session
        self.blender = blender_context

    async def run_in_thread(self, func: Callable, *args, **kwargs) -> Any:
        """Run a synchronous function in a separate thread."""
        loop = asyncio.get_running_loop()
        try:
            return await loop.run_in_executor(None, lambda: func(*args, **kwargs))
        except IntegrityError as e:
            self.db.rollback()
            raise HTTPException(status_code=400, detail="Database integrity error: likely duplicate name or missing relationship.")
        except OperationalError as e:
            self.db.rollback()
            raise HTTPException(status_code=500, detail="Database operational error: missing table or connection issue.")
        except SQLAlchemyError as e:
            self.db.rollback()
            raise HTTPException(status_code=500, detail="A database error occurred.")
