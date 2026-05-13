1. Load config
    - suffix_map
    - user_created_classes

2. Select folder
    - ask user for path
    - validate path

3. Scan files
    - only current folder in V1
    - collect file list
    - count total files
    - count suffixes
4. Classify by suffix
    - if suffix exists in suffix_map:
        assign category
    - if suffix is unknown:
        ask user:
            a. add to existing class
            b. create new class
            c. put into Others

5. Preview result
    - show file -> target folder
    - show number of files to move
    - show number of folders to create

6. Confirm and execute
    - if yes: move files
    - if no: cancel

7. Save config
    - save learned suffixes
    - save created classes
