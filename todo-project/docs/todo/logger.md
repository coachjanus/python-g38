Module todo.logger
==================

Functions
---------

`get_logger(module_name: str) ‑> logging.Logger`
:   Configures and returns a centralized logger mapping to todo.log.

Classes
-------

`ModuleFilter(ignore_modules: list[str] = None)`
:   Filters out overly verbose telemetry from interactive UI sessions.
    
    Initialize a filter.
    
    Initialize with the name of the logger which, together with its
    children, will have its events allowed through the filter. If no
    name is specified, allow every event.

    ### Ancestors (in MRO)

    * logging.Filter

    ### Methods

    `filter(self, record: logging.LogRecord) ‑> bool`
    :   Determine if the specified record is to be logged.
        
        Returns True if the record should be logged, or False otherwise.
        If deemed appropriate, the record may be modified in-place.