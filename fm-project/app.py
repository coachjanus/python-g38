import os
import time
import hashlib
import shelve
from pathlib import Path

def hash_file(filepath):
    """Compute SHA256 hash. Обчислити хеш SHA256"""
    hasher = hashlib.sha256()
    try:
        with open(filepath, 'rb') as f:
            while chunk := f.read(4096):
                hasher.update(chunk)
        return hasher.hexdigest()
    except (IOError, FileNotFoundError):
        return None

def scan_directory(path):
    """Get all file hashes in directory. Отримати всі хеші файлів у каталозі"""
    hashes = {}
    path = Path(path).resolve()
    for root, _, files in os.walk(path):
        for f in files:
            filepath = os.path.join(root, f)
            file_hash = hash_file(filepath)
            if file_hash:
                hashes[filepath] = file_hash
    return hashes

def monitor_with_sync(monitor_path, db_path='hashes.db', interval=1):
    """File monitoring loop with sync() for immediate persistence."""
    print(f"Monitoring {monitor_path}... Ctrl+C to stop")
    
    while True:
        try:
            # Scan current state
            current_hashes = scan_directory(monitor_path)
            
            # Load previous hashes with sync context
            previous_hashes = {}
            with shelve.open(db_path) as db:
                previous_hashes = dict(db)
            
            # Detect changes
            changes_detected = False
            for filepath, current_hash in current_hashes.items():
                if filepath not in previous_hashes:
                    print(f"NEW: {filepath}")
                    changes_detected = True
                elif previous_hashes[filepath] != current_hash:
                    print(f"CHANGED: {filepath}")
                    changes_detected = True
            
            # Detect deletions
            for filepath in previous_hashes:
                if filepath not in current_hashes:
                    print(f"DELETED: {filepath}")
                    changes_detected = True
            
            # Atomic update with sync()
            if changes_detected:
                with shelve.open(db_path) as db:
                    db.clear()
                    for filepath, hsh in current_hashes.items():
                        if hsh:
                            db[filepath] = hsh
                    db.sync()  # IMMEDIATE disk write
                    print("✓ Database synced")
            
            time.sleep(interval)
            
        except KeyboardInterrupt:
            print("\nStopping...")
            break
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(1)

# if __name__ == '__main__':
    # path = input("Enter path to monitor (Enter for current): ").strip() or '.'
    # monitor_with_sync(path)
