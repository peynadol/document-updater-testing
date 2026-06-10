### Bug 1: When a document exists in both originals and updates, all other originals don't get copied into finals

**Description**: When any file exists in both originals and updates, all other files that only exist in originals are dropped from finals

**Steps to reproduce**:
1. Create a file in the originals directory called ```Doe``` containing:
```
Dr John Doe
6 Leslie Ferry
North Hayley
NG15 5GY
```
2. Create a file in originals called ```Coach``` containing:
```
Dr Alex Coach
50 Commercial Street
London
E1 6LT
```
3. Create a file in updates called ```Coach``` containing:
```
Dr Alex Coach
Makers Academy
Zetland House
London
EC2A 4HJ
```
4. Add ```Doe``` and ```Coach``` to the allowlist
5. Run ```python3 document_updater.py target_directory```
6. Observe ```Doe``` isn't in finals

**Expected**: ```Doe``` and ```Coach``` to be in the finals directory.

**Actual**: ```Doe``` does not appear in the finals directory.

### Bug 2: Program has a limit of 64 files, anything beyond this doesn't make it into finals

**Summary**: Regardless of how many files are in originals or updates, the program will only ever copy a maximum of 64 files into the finals directory.

**Before reproduction**:
1. Ensure originals directory is empty
2. Ensure updates directory is empty
3. Ensure finals directory is empty
4. Ensure allowlist is empty

**Steps to reproduce**:
1. Run ```generate_test_data.py``` to populate originals with test data and generate
2. Run ```python3 document_updater.py target_directory```
3. Run ```ls target_directory/finals | wc -l``` to count files in finals

**Expected**: All files in originals to also be in finals.

**Actual**: Only 64 files appear in finals, regardless of how many originals exist.