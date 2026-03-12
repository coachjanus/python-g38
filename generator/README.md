# directory walk

```py

from os import scandir
from os.path import isfile, join, exists
import pathlib

# A helper function to read only files from a directory:

def get_files(path):
    path = pathlib.Path(path)
    for entry in path.rglob('*'):
        # entry is a Path; use Path methods directly
        if entry.is_file():
            yield entry

# Another helper function to get only the subdirectories:

def get_directories(path):
    path = pathlib.Path(path)
    try:
        entries = path.iterdir()
    except (PermissionError, OSError):
        return
    for entry in entries:
        # use Path methods directly; yield Path objects for consistency
        if entry.is_dir():
            yield entry
# Now use these functions to recursively get all files within a directory and all its subdirectories (using generators):

def get_files_recursive(directory):
    yield from get_files(directory)
    for subdirectory in get_directories(directory):
        yield from get_files_recursive(subdirectory)

SKIP_DIRS = ["temp", "temporary_files", "logs"]

def get_all_items(root: pathlib.Path, exclude=SKIP_DIRS):
    for item in root.iterdir():
        if item.name in exclude:
            continue
        yield item
        if item.is_dir():
            yield from get_all_items(item)
            
# Приклад використання:
# large_dir = pathlib.Path("/home/janus/projects/python")
large_dir = pathlib.Path("/home/janus/projects/")
print(large_dir)
print(list(get_all_items(large_dir)))
```


## yield-project directory monitor


```py

import sys
from monitor import watch_directory

def main():
    path_to_watch = sys.argv[1] if len(sys.argv) > 1 else "."
    
    print(f"yield-project directory monitor")
    print(f"Monitoring: {path_to_watch}")
    print("Press Ctrl+C to stop.")
    
    try:
        for event in watch_directory(path_to_watch):
            print(f"[{event['event'].upper()}] {event['path']}")
    except KeyboardInterrupt:
        print("\nMonitor stopped.")

if __name__ == "__main__":
    main()
```

## Monitors a directory for changes (creation, modification, deletion) and yields events.

```py
import os
import time
import threading
from pathlib import Path
from typing import Iterator, Dict


def get_directory_state(path: str) -> Dict[str, float]:
    """
    Returns a dictionary mapping file paths to their last modification times.
    """
    state = {}
    dirs_to_scan = [path]
    
    while dirs_to_scan:
        current_dir = dirs_to_scan.pop()
        try:
            with os.scandir(current_dir) as it:
                for entry in it:
                    try:
                        if entry.is_dir():
                            if not entry.is_symlink():
                                dirs_to_scan.append(entry.path)
                        else:
                            # Store the modification time
                            state[entry.path] = entry.stat().st_mtime
                    except OSError:
                        # File might have been deleted or we might not have permission
                        pass
        except OSError:
            pass
            
    return state


def watch_directory(path: str, poll_interval: float = 1.0, stop_event: threading.Event = None) -> Iterator[Dict[str, str]]:
    """
    Monitors a directory for changes (creation, modification, deletion) and yields events.
    """
    path_obj = Path(path)
    if not path_obj.exists() or not path_obj.is_dir():
        raise ValueError(f"Path '{path}' is not a valid directory.")
        
    if stop_event is None:
        stop_event = threading.Event()

    print(f"Starting to monitor directory: {path}")

    # Initial state snapshot
    current_state = get_directory_state(path)

    while not stop_event.is_set():
        time.sleep(poll_interval)
        
        # Get new state snapshot
        new_state = get_directory_state(path)
        
        # Check for created or modified files
        for file_path, mtime in new_state.items():
            if file_path not in current_state:
                yield {"event": "created", "path": file_path}
            elif current_state[file_path] < mtime:
                yield {"event": "modified", "path": file_path}
                
        # Check for deleted files
        for file_path in current_state.keys():
            if file_path not in new_state:
                yield {"event": "deleted", "path": file_path}
                
        # Update current state
        current_state = new_state

```
