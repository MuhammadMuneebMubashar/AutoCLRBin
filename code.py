import ctypes
import sys

def clear_recycle_bin():
    """Clear the Windows Recycle Bin silently."""
    
    if sys.platform != "win32":
        print("❌ This script only runs on Windows.")
        return

    SHERB_NOCONFIRMATION = 0x00000001  # No confirmation dialog
    SHERB_NOPROGRESSUI   = 0x00000002  # No progress bar
    SHERB_NOSOUND        = 0x00000004  # No sound on completion

    shell32 = ctypes.windll.shell32
    result = shell32.SHEmptyRecycleBinW(None, None, SHERB_NOCONFIRMATION | SHERB_NOPROGRESSUI | SHERB_NOSOUND)

    # 0 = Success, 0x80070057 = Already empty
    if result == 0:
        print("✅ Recycle Bin cleared successfully.")
    elif result == -2147418113 or result == 0x80070057:
        print("ℹ️  Recycle Bin is already empty.")
    else:
        print(f"⚠️  Unexpected return code: {hex(result)}")

if __name__ == "__main__":
    print("🗑️  Clearing Windows Recycle Bin...")
    clear_recycle_bin()