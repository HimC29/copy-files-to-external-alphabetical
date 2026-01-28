# File Copier

[![File Copier](https://img.shields.io/badge/File%20Copier-Python%20Script-blue)](https://github.com/HimC29/File-Copier)

A Python script to copy all files from one folder to another in alphabetical order, with options to clear existing files first. Works on any folder, not limited to SD cards or removable drives.  

> WARNING: Use with caution. Deleting existing files is permanent. Make sure you select the correct destination folder.

---

## Features

- Detects all files in the source folder and sorts them alphabetically
- Safely handles existing files in the destination folder
- Deletes directories and files if needed
- Works with any type of file
- Fully compatible with Linux, Windows, and macOS

---

## How to Use

1. Clone the repo:
```
   git clone https://github.com/HimC29/File-Copier.git
   cd File-Copier
```

2. Run the script:
```
   python3 file_copier.py
```

3. Follow the prompts:
   - Enter the folder with files you want to copy
   - Enter the destination folder
   - If there are existing files, choose whether to delete them first

---

## Example

```
- Enter source folder: /home/user/Documents/ToCopy
- Enter destination folder: /home/user/Desktop/Destination

- Found 5 existing files. Delete them first? (yes/no): yes
- Cleared existing files

- Copying files...
- 1/10 - file1.txt
- 2/10 - file2.png
- Done! Copied 10 files.
```

---

## Contributing

Want to improve this script? Contributions are welcome!
- Add filters for specific file types
- Skip hidden files or handle permissions
- Add support for advanced path formats

---

## License

MIT License – feel free to use and modify File Copier.