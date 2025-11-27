import os
import sys
import platform
import subprocess
import urllib.request
import zipfile
import shutil

# --- Configuration ---
FFMPEG_VERSION = "5.1.2" # A stable, widely compatible version
FFMPEG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ffmpeg")
FFMPEG_BIN_PATH = os.path.join(FFMPEG_DIR, "bin")

# --- Helper Functions ---

def install_python_dependencies():
    """Installs required Python packages using pip."""
    print("--- 1. Installing Python Dependencies (yt-dlp) ---")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "yt-dlp"])
        print("[SUCCESS] yt-dlp installed successfully.")
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Failed to install yt-dlp: {e}")
        sys.exit(1)

def download_ffmpeg():
    """Downloads and extracts the correct ffmpeg binary for the current OS."""
    print("\n--- 2. Downloading and Extracting FFmpeg ---")
    
    system = platform.system()
    
    if system == "Windows":
        url = f"https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-full-shared.7z" # Using a reliable Windows build source
        archive_name = "ffmpeg.7z"
        # Note: 7z is common, but for simplicity, we'll use a zip if available or instruct user to install 7z
        # For this script, we'll assume a standard zip/tar build for simplicity and cross-platform compatibility.
        # Let's use a common zip distribution for simplicity.
        url = "https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-win64-gpl.zip"
        archive_name = "ffmpeg-win.zip"
        
    elif system == "Linux":
        # For Linux, it's best to use the package manager (apt/yum/dnf)
        print("[INFO] On Linux, it is highly recommended to install ffmpeg via your distribution's package manager (e.g., 'sudo apt install ffmpeg').")
        print("[INFO] Skipping binary download for Linux to avoid compatibility issues.")
        return
        
    elif system == "Darwin": # macOS
        # For macOS, Homebrew is the standard, but we can provide a binary as a fallback
        print("[INFO] On macOS, it is highly recommended to install ffmpeg via Homebrew ('brew install ffmpeg').")
        print("[INFO] Skipping binary download for macOS.")
        return
    else:
        print(f"[WARNING] Unsupported operating system: {system}. Skipping ffmpeg download.")
        return

    # Proceed with download for Windows only (as it's the most common case where a binary is needed)
    if system == "Windows":
        try:
            print(f"[INFO] Downloading FFmpeg from: {url}")
            urllib.request.urlretrieve(url, archive_name)
            
            # Clean up previous installation
            if os.path.exists(FFMPEG_DIR):
                shutil.rmtree(FFMPEG_DIR)
            os.makedirs(FFMPEG_DIR, exist_ok=True)

            print("[INFO] Extracting FFmpeg...")
            with zipfile.ZipFile(archive_name, 'r') as zip_ref:
                # Find the root folder inside the zip (e.g., ffmpeg-master-latest-win64-gpl)
                root_folder = [name for name in zip_ref.namelist() if name.endswith('/') and name.count('/') == 1][0]
                zip_ref.extractall(FFMPEG_DIR)
            
            # Move contents up one level to clean up the directory structure
            extracted_path = os.path.join(FFMPEG_DIR, root_folder.strip('/'))
            for item in os.listdir(extracted_path):
                shutil.move(os.path.join(extracted_path, item), FFMPEG_DIR)
            shutil.rmtree(extracted_path)
            
            os.remove(archive_name)
            print(f"[SUCCESS] FFmpeg extracted to: {FFMPEG_DIR}")
            
        except Exception as e:
            print(f"[ERROR] Failed to download or extract FFmpeg: {e}")
            print("[HINT] You may need to install 7-Zip or manually download ffmpeg.")
            return

def add_ffmpeg_to_path():
    """Adds the ffmpeg bin directory to the system PATH."""
    print("\n--- 3. Adding FFmpeg to System PATH ---")
    
    system = platform.system()
    
    if system == "Windows":
        # Windows PATH modification requires admin rights and is complex.
        # We will provide instructions and a temporary solution.
        print("[WARNING] Modifying the system PATH on Windows requires Administrator privileges.")
        print(f"[INFO] The FFmpeg binary is located at: {FFMPEG_BIN_PATH}")
        print("Please run the following command in an **Administrator Command Prompt** to permanently add it to your PATH:")
        print(f'  setx PATH "%PATH%;{FFMPEG_BIN_PATH}"')
        print("[INFO] For this session, you can manually add it by running:")
        print(f'  set PATH=%PATH%;{FFMPEG_BIN_PATH}')
        
    elif system in ["Linux", "Darwin"]:
        # For Linux/macOS, we add it to the user's shell profile (~/.bashrc, ~/.zshrc)
        profile_file = os.path.expanduser("~/.bashrc")
        if os.path.exists(os.path.expanduser("~/.zshrc")):
            profile_file = os.path.expanduser("~/.zshrc")
            
        export_line = f'export PATH="$PATH:{FFMPEG_BIN_PATH}"'
        
        try:
            with open(profile_file, "r") as f:
                content = f.read()
            
            if export_line not in content:
                with open(profile_file, "a") as f:
                    f.write(f"\n# Added by File Downloader Setup\n{export_line}\n")
                print(f"[SUCCESS] Added FFmpeg to your shell profile ({profile_file}).")
                print("[INFO] Please run 'source ~/{profile_file.split('/')[-1]}' or restart your terminal for changes to take effect.")
            else:
                print(f"[INFO] FFmpeg path already exists in {profile_file}.")
                
        except Exception as e:
            print(f"[ERROR] Could not modify shell profile: {e}")
            print(f"[HINT] Please manually add the following line to your shell profile: {export_line}")
            
    else:
        print(f"[WARNING] Cannot automatically add FFmpeg to PATH on {system}.")

def main():
    """Main setup routine."""
    print("=====================================================")
    print("       High-Speed File Downloader Setup Script       ")
    print("=====================================================")
    
    install_python_dependencies()
    download_ffmpeg()
    add_ffmpeg_to_path()
    
    print("\n=====================================================")
    print("[SETUP COMPLETE] You can now run 'python3 main.py'.")
    print("=====================================================")

if __name__ == "__main__":
    main()
