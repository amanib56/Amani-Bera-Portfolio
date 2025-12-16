# Manga Manager

A Python script for organizing and managing manga/webtoon files with automated folder creation and batch file renaming capabilities.

## Features

- **Volume Management**: Create organized volume folders with standard subfolders
- **Chapter Organization**: Add chapters to volumes with proper folder structure
- **Batch File Renaming**: Automatically rename image files with sequential numbering
- **Directory Management**: Change working directory without restarting the application
- **Progress Tracking**: Visual progress bars for file operations using tqdm

## Folder Structure

The script creates a standardized folder structure for manga organization:

```
Project Root/
└── Volumes/
    └── Volume_X/
        ├── Covers/
        ├── Icons/
        ├── Chapters/
        │   └── Chapter_Y/
        │       └── (image files)
        ├── Storyboards/
        └── Mobile/
```

## Requirements

- Python 3.x
- tqdm library for progress bars

Install dependencies:
```bash
pip install tqdm
```

## Usage

Run the script:
```bash
python Manga_Manager.py
```

### Menu Options

1. **Add Chapter** - Creates a new chapter folder within a specified volume
2. **Add Volume** - Creates a new volume with all standard subfolders
3. **Rename Chapter Pages** - Batch renames image files in a chapter with sequential numbering (001, 002, etc.)
4. **Change Directory Path** - Updates the working directory path
5. **Exit** - Closes the application

### File Naming Convention

When renaming chapter pages, files are renamed following this pattern:
- `Chapter_X_001.jpg`
- `Chapter_X_002.jpg`
- `Chapter_X_003.jpg`
- etc.

The script automatically:
- Filters out non-image files (only processes .png, .jpg, .jpeg)
- Sorts files before renaming to ensure proper order
- Uses zero-padded numbering (001, 002, etc.)

## Example Workflow

1. Start the application and set your project directory
2. Create a new volume (e.g., Volume_1)
3. Add chapters to the volume (e.g., Chapter_1, Chapter_2)
4. Place your image files in the chapter folders
5. Use the rename function to standardize file names

## Error Handling

The script includes comprehensive error handling for:
- Invalid directory paths
- Missing folders
- File operation failures
- Non-image files in chapter directories

## Notes

- The script uses console output prefixed with `[CONSOLE]` for better readability
- All operations are logged to the console with success/failure messages
- The application maintains the current directory path between operations
- File renaming operations include a progress bar for large batches

## Author

Created for manga and webtoon organization and management.