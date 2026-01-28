import os
import shutil
from pathlib import Path

def get_files(folder):
    """Returns a sorted list of files/folders in the directory."""
    try:
        return sorted(os.listdir(folder))
    except FileNotFoundError:
        return []

def get_removable():
    """Detects removable storage devices on Linux."""
    mounts = []
    try:
        with open("/proc/mounts", "r") as f:
            for line in f:
                parts = line.split()
                if len(parts) < 2:
                    continue
                device, mountpoint = parts[0], parts[1]

                if not device.startswith("/dev/"):
                    continue

                # Handle standard sda1 and nvme0n1p1 naming
                block = Path(device).name
                if "nvme" in block:
                    # Strip partition (p1) to get the base device
                    block = block.split('p')[0]
                else:
                    # Strip numbers to get 'sda' from 'sda1'
                    block = block.rstrip("0123456789")

                removable = Path(f"/sys/block/{block}/removable")
                if removable.exists() and removable.read_text().strip() == "1":
                    mounts.append(Path(mountpoint))
    except FileNotFoundError:
        print("❌ System error: /proc/mounts not found. This script requires Linux.")
        return []

    return list(dict.fromkeys(mounts))

def select_removable():
    storage = get_removable()
    if not storage:
        print("❌ No removable storage detected. Make sure it is mounted.")
        return None

    print("\n💾 Detected removable storage:")
    for i, card in enumerate(storage, 1):
        print(f"  {i}. {card}")

    while True:
        choice = input("\nSelect removable storage number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(storage):
            return storage[int(choice) - 1]
        print("❌ Invalid selection")

def select_folder():
    print("\n📁 Select Source Folder")
    user_input = input("Enter path: ").strip()
    folder = Path(user_input)

    if not folder.is_dir():
        print("❌ Folder not found")
        return None

    files = get_files(folder)
    if not files:
        print("❌ No files found in that directory")
        return None

    print(f"✓ Found {len(files)} items")
    return folder

def copy_files(src, dst):
    # 1. Check Permissions/Create Directory
    try:
        dst.mkdir(exist_ok=True, parents=True)
    except PermissionError:
        print("\n❌ Error: Permission Denied.")
        print("Please run this program with sudo: 'sudo python3 file_copier.py'")
        return
    except Exception as e:
        print(f"❌ Unexpected Error: {e}")
        return

    # 2. Handle Cleanup
    existing = get_files(dst)
    if existing:
        print(f"\n⚠️  Found {len(existing)} existing files in destination")
        if input("Delete them first? (yes/no): ").lower() == "yes":
            try:
                for f in existing:
                    f_path = dst / f
                    if f_path.is_file() or f_path.is_symlink():
                        os.remove(f_path)
                    elif f_path.is_dir():
                        shutil.rmtree(f_path)
                print("✓ Cleared existing files")
            except PermissionError:
                print("❌ Error: Permission Denied during cleanup. Try using sudo.")
                return

    # 3. Final Confirmation & Copy
    files = get_files(src)
    print("\nFiles will be copied in alphabetical order.")
    if input("Proceed? (yes/no): ").lower() != "yes":
        print("❌ Cancelled")
        return

    print("\n📁 Copying files and folders...")
    try:
        for i, f in enumerate(files, 1):
            src_path = src / f
            dst_path = dst / f
            
            if src_path.is_dir():
                # Copy the entire directory and its contents
                shutil.copytree(src_path, dst_path, dirs_exist_ok=True)
                print(f"📁 {i:3d}/{len(files)} - {f} (Directory)")
            else:
                # Copy individual file
                shutil.copy2(src_path, dst_path)
                print(f"✓ {i:3d}/{len(files)} - {f}")
                
        print("\n✨ Done! All items copied successfully.")
    except PermissionError:
        print("\n❌ Error: Permission Denied during copy. Some files may not have copied.")
    except Exception as e:
        print(f"\n❌ Error during copy: {e}")

def main():
    print("=" * 60)
    print("FILE COPIER: ALPHABETICAL REMOVABLE STORAGE")
    print("=" * 60)

    src_folder = select_folder()
    if not src_folder:
        return

    dest_drive = select_removable()
    if not dest_drive:
        return

    copy_files(src_folder, dest_drive)

if __name__ == "__main__":
    main()