from pathlib import Path
import sys
from config import APP_NAME

def init_database(target: Path) -> int|Path:
    """Initialize database directory."""

    db_dir = Path.home() / '.config' / APP_NAME
    
    try:

        db_dir.mkdir(parents=True, exist_ok=True)

        print(f"✅ Database initialized at: {db_dir}")
        target = db_dir / f'{target}.db'
        
        if not target.exists():
            target.touch()

        print(f"✅ Using database file: {target}")
        return target

    except Exception as e:
        print(f"❌ Failed to initialize database: {e}", file=sys.stderr)
        return 