import sys
import os
import time
from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError

# --- Configuration and Mapping ---

# Map user-friendly quality to yt-dlp format selectors
QUALITY_MAP = {
    "1": "480",  # 360p
    "2": "848",  # 480p
    "3": "1280", # 720p
    "4": "1920", # 1080p
    "5": "best"  # Highest
}

# --- Global State for Progress Bar ---
# Used to store the total file size once known
TOTAL_BYTES = 0
FILE_NAME = "Unknown File"

# --- Helper Functions ---

def get_ydl_opts(format_choice, quality_choice, output_dir, cookies_file=None):
    """Constructs the yt-dlp options dictionary based on user choices."""
    
    output_template = os.path.join(output_dir, '%(title)s.%(ext)s')
    
    ydl_opts = {
        'outtmpl': output_template,
        'noplaylist': True,
        'progress_hooks': [progress_hook],
        'retries': 5,
        'fragment_retries': 5,
        'concurrent_fragment_downloads': 8,
        'http_chunk_size': 1024 * 512,
        'external_downloader': 'aria2c',
        'external_downloader_args': ['-x', '16', '-k', '1M'],
        'postprocessors': [],
        'quiet': True, # Crucial for custom progress bar to work without yt-dlp's default output
        'noprogress': True, # Disable yt-dlp's built-in progress bar
    }

    # Add cookies file if provided
    if cookies_file and os.path.exists(cookies_file):
        ydl_opts['cookiefile'] = cookies_file
        print(f"[INFO] Using cookies from: {cookies_file}")
    elif cookies_file:
        print(f"[WARNING] Cookies file not found at: {cookies_file}. Proceeding without cookies.")

    # Format selection logic
    if format_choice == '2': # MP3
        ydl_opts['format'] = 'bestaudio/best'
        ydl_opts['postprocessors'].append({
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        })
    elif format_choice == '1': # MP4
        # Map quality choice to resolution
        res = QUALITY_MAP.get(quality_choice, "best")
        # Select best video and audio streams, then merge them
        ydl_opts['format'] = f"bestvideo[height<={res}][ext=mp4]+bestaudio[ext=m4a]/best"
    else: # Other/Best
        ydl_opts['format'] = 'best'

    return ydl_opts

def progress_hook(d):
    """Custom progress hook for clean CLI output with ETA and file info."""
    global TOTAL_BYTES, FILE_NAME
    
    if d['status'] == 'downloading':
        # Update global state
        if d.get('total_bytes') or d.get('total_bytes_estimate'):
            TOTAL_BYTES = d.get('total_bytes') or d.get('total_bytes_estimate')
        if d.get('filename'):
            FILE_NAME = os.path.basename(d['filename'])
            
        downloaded_bytes = d.get('downloaded_bytes', 0)
        eta = d.get('eta', 0)
        
        if TOTAL_BYTES > 0:
            percent = (downloaded_bytes / TOTAL_BYTES) * 100
            downloaded_mb = downloaded_bytes / (1024 * 1024)
            total_mb = TOTAL_BYTES / (1024 * 1024)
            
            # Progress bar visualization
            bar_length = 50
            filled_length = int(bar_length * percent // 100)
            bar = '█' * filled_length + '-' * (bar_length - filled_length)
            
            # Clear previous line and print new progress
            sys.stdout.write('\r' + ' ' * 100) # Clear line
            sys.stdout.write(f"\r[{bar}] {percent:.2f}% | {downloaded_mb:.2f}MB / {total_mb:.2f}MB | ETA: {eta}s")
            sys.stdout.flush()
            
    elif d['status'] == 'finished':
        sys.stdout.write('\r' + ' ' * 100) # Clear line
        print(f"\r[SUCCESS] Download Complete: {FILE_NAME}")
    elif d['status'] == 'error':
        sys.stdout.write('\r' + ' ' * 100) # Clear line
        print(f"\r[ERROR] An error occurred during download.")

def get_user_input(prompt, valid_choices):
    """Helper function to get and validate user input."""
    while True:
        try:
            choice = input(prompt).strip()
            if choice in valid_choices:
                return choice
            print(f"Invalid choice. Please enter one of: {', '.join(valid_choices)}")
        except EOFError:
            print("\nOperation cancelled.")
            sys.exit(0)
        except Exception as e:
            print(f"An error occurred: {e}")

def select_format():
    """Presents the format selection menu."""
    print("\n--- Format Selection ---")
    print("1. MP4 (Video + Audio)")
    print("2. MP3 (Audio Only)")
    print("3. Best Available (Let yt-dlp decide)")
    return get_user_input("Select format (1-3): ", ['1', '2', '3'])

def select_quality():
    """Presents the quality selection menu for MP4."""
    print("\n--- Quality Selection (MP4) ---")
    print("1. 360p")
    print("2. 480p")
    print("3. 720p")
    print("4. 1080p")
    print("5. Highest Available")
    return get_user_input("Select quality (1-5): ", ['1', '2', '3', '4', '5'])

# --- Main Logic ---

def main():
    """Main function for the interactive downloader."""
    print("=====================================================")
    print("  High-Speed File Downloader (Interactive CLI)  ")
    print("=====================================================")
    
    # 1. Get URL
    url = input("Enter the URL to download: ").strip()
    if not url:
        print("[ERROR] URL cannot be empty.")
        sys.exit(1)
        
    # 2. Get Cookies File Path (New Step for Authenticated Downloads)
    cookies_file = input("Enter path to cookies file (optional, press Enter to skip): ").strip()
    
    # 3. Select Format
    format_choice = select_format()
    
    # 4. Select Quality (if MP4)
    quality_choice = '5' # Default to highest
    if format_choice == '1':
        quality_choice = select_quality()
        
    # 5. Set Output Directory
    output_dir = os.path.expanduser('~/Downloads')
    os.makedirs(output_dir, exist_ok=True)

    print(f"\n[INFO] Starting download...")
    
    ydl_opts = get_ydl_opts(format_choice, quality_choice, output_dir, cookies_file)

    try:
        with YoutubeDL(ydl_opts) as ydl:
            # The progress hook will handle all output
            ydl.download([url])
            
    except DownloadError as e:
        print(f"\n[FATAL ERROR] Download failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n[FATAL ERROR] An unexpected error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
