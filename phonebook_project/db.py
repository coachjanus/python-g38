import sys
from pathlib import Path
import pickle
    
def init_database(db_dir: Path) -> int:
    """Initialize database directory."""
    try:
        db_dir = db_dir.expanduser().resolve()
        db_dir.mkdir(parents=True, exist_ok=True)
        print(f"✅ Database initialized at: {db_dir}")
        return db_dir
    except Exception as e:
        print(f"❌ Failed to initialize database: {e}", file=sys.stderr)
        return 1
  
def use_database_file(target: Path) -> int:
    try:
        target = target.expanduser().resolve()
        target_dir = target.parent
        print(f"Target file: {target}")
        print(f"Target directory: {target_dir}")
        if not target_dir.exists():
            print(f"❌ Directory does not exist: {target_dir}", file=sys.stderr)
            return 1
        if not target_dir.is_dir():
            print(f"❌ Not a directory: {target_dir}", file=sys.stderr)
            return 1
        if not target.exists():
            print(f"❌ File does not exist, creating: {target}")
            target.touch()
            print(f"✅ Using database file: {target}")
            return 0
    except Exception as e:
        print(f"❌ Error handling database file: {e}", file=sys.stderr)
        return 1

def save_contacts(contacts, db_name='db.pkl'):
    with open(db_name, "wb") as f:
        pickle.dump(contacts, f)

def load_contacts(db_name: str):
    """Load contacts from file."""
    try:
        with open(db_name, "rb") as f:
            return pickle.load(f)
    except (FileNotFoundError, EOFError, pickle.UnpicklingError):
        return {}