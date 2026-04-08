import asyncio
import os
import sys

# Add current directory to path
sys.path.append(os.getcwd())

from letta.orm import Base
from letta.server.db import engine
from letta.settings import settings

async def init_db():
    print(f"Initializing database at {settings.letta_dir}...")
    try:
        async with engine.begin() as conn:
            # For SQLite, metadata.create_all works great
            await conn.run_sync(Base.metadata.create_all)
        print("Database initialized successfully.")
    except Exception as e:
        print(f"Failed to initialize database: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(init_db())
