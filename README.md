# High-Speed Interactive File Downloader

This is a minimal, robust, and highly optimized Command Line Interface (CLI) tool for downloading videos and audio from various sources, powered by the powerful `yt-dlp` library.

It features an interactive menu for easy format and quality selection, a custom real-time progress bar, and is optimized for high-speed downloads using parallel connections.

## ✨ Features

*   **Minimal & Compatible:** Pure Python CLI with minimal dependencies, ensuring maximum compatibility across Windows, macOS, and Linux.
*   **High-Speed:** Leverages `yt-dlp`'s advanced features like **concurrent fragment downloads** and **`aria2c` integration** for maximum download throughput.
*   **Interactive Menu:** Guides the user through format (MP4/MP3) and quality selection with clear, numbered options.
*   **Custom Progress Bar:** Displays real-time progress with percentage, downloaded/total size, and Estimated Time of Arrival (ETA).
*   **Authenticated Downloads:** Supports using a **cookies file** to download content from websites requiring login or age verification.
*   **Automated Setup:** Includes a `setup.py` script to automatically install Python dependencies and configure the necessary `ffmpeg` tool.

## 🚀 Installation and Setup

Follow these steps to get the downloader running on your system.

### Prerequisites

*   **Python 3.x:** Ensure you have Python 3 installed.
*   **Git:** Required to clone the repository.

### Step 1: Clone the Repository

Open your terminal or command prompt and run:

```bash
git clone <REPOSITORY_URL>
cd <REPOSITORY_NAME>
```

### Step 2: Install Python Dependencies

Install the required Python packages using `pip`:

```bash
pip install -r requirements.txt
```

### Step 3: Run the Automated Setup

The `setup.py` script will install the necessary `yt-dlp` library and configure the external dependency, `ffmpeg`, which is required for merging video/audio streams and converting to MP3.

```bash
python3 setup.py
```

**Important Notes on `ffmpeg` Setup:**

| Operating System | Action | Note |
| :--- | :--- | :--- |
| **Windows** | The script downloads and extracts `ffmpeg`. It will then provide a command to run in an **Administrator Command Prompt** to permanently add `ffmpeg` to your system PATH. | **You MUST run the provided `setx` command as an Administrator.** |
| **Linux/macOS** | The script will recommend installing `ffmpeg` via your system's package manager (`apt`, `brew`) and will automatically add the path to your shell profile (`.bashrc` or `.zshrc`). | **Restart your terminal** or run `source ~/.bashrc` (or `~/.zshrc`) for the changes to take effect. |

## 💻 Usage

Once setup is complete, run the main script interactively:

```bash
python3 main.py
```

The script will prompt you for the following:

1.  **URL:** The link to the video or media you wish to download.
2.  **Cookies File Path (Optional):** If the content is behind a login or age-gate, enter the path to a `cookies.txt` file exported from your browser. Press Enter to skip if not needed.
3.  **Format Selection:** Choose between MP4, MP3, or Best Available.
4.  **Quality Selection:** If MP4 is chosen, select the desired video resolution.

### Example Session

```
=====================================================
  High-Speed File Downloader (Interactive CLI)  
=====================================================
Enter the URL to download: https://www.youtube.com/watch?v=dQw4w9WgXcQ
Enter path to cookies file (optional, press Enter to skip): 

--- Format Selection ---
1. MP4 (Video + Audio)
2. MP3 (Audio Only)
3. Best Available (Let yt-dlp decide)
Select format (1-3): 1

--- Quality Selection (MP4) ---
1. 360p
2. 480p
3. 720p
4. 1080p
5. Highest Available
Select quality (1-5): 4

[INFO] Starting download...
[██████████████████████████████████████████████████] 100.00% | 12.50MB / 12.50MB | ETA: 0s
[SUCCESS] Download Complete: Rick Astley - Never Gonna Give You Up (Official Music Video).mp4
```
