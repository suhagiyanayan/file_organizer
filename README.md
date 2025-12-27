# 📂 Django File Organizer

A Django-based web application that automatically organizes files in a folder by categorizing them into subdirectories based on their file extensions.

## 🌟 Features

- **Automatic File Organization**: Organize files into predefined categories (Documents, Images, Videos, Music, Code, etc.)
- **Undo Functionality**: Restore all organized files to their original locations
- **Action History**: View complete history of all file organization operations
- **User-Friendly Interface**: Clean Bootstrap 5 UI with responsive design
- **Database Tracking**: All file movements are tracked in the database for accountability
- **Multiple File Categories**: Supports 11+ file categories with 100+ file extensions

## 📋 Supported File Categories

| Category | File Extensions |
|----------|----------------|
| **Documents** | .pdf, .docx, .txt, .xlsx, .doc, .pptx, .ppt, .odt, .ods, .odp, .rtf, .tex, .csv |
| **Images** | .jpg, .jpeg, .png, .gif, .bmp, .svg, .webp, .tiff, .ico, .heic, .raw |
| **Videos** | .mp4, .avi, .mov, .mkv, .flv, .wmv, .webm, .m4v, .mpeg, .mpg, .3gp |
| **Music** | .mp3, .wav, .aac, .flac, .ogg, .wma, .m4a, .opus, .aiff |
| **Archives** | .zip, .rar, .tar, .gz, .7z, .bz2, .xz, .tar.gz, .tgz, .tar.bz2 |
| **Code** | .py, .js, .java, .cpp, .c, .html, .css, .php, .rb, .go, .rs, .ts, .jsx, .tsx, .sh, .bat, .swift, .kt |
| **Executables** | .exe, .msi, .apk, .app, .deb, .dmg, .rpm |
| **Fonts** | .ttf, .otf, .woff, .woff2, .eot |
| **Data** | .json, .xml, .yaml, .yml, .sql, .db, .sqlite, .mdb |
| **Ebooks** | .epub, .mobi, .azw, .azw3 |
| **Disk Images** | .iso, .img, .vhd, .vmdk |
| **Others** | Any file extension not listed above |

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository** (or navigate to the project directory)
```bash
cd file_organizer
```

2. **Create a virtual environment** (recommended)
```bash
python -m venv venv
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate  # On Windows
```

3. **Install required dependencies**
```bash
pip install django
pip install django-bootstrap5
```

4. **Apply database migrations**
```bash
python manage.py migrate
```

5. **Create a superuser** (optional, for admin access)
```bash
python manage.py createsuperuser
```

6. **Run the development server**
```bash
python manage.py runserver
```

7. **Access the application**
Open your browser and navigate to: `http://127.0.0.1:8000/`

## 📖 Usage

### Organizing Files

1. Open the application in your browser
2. Enter the full path of the folder you want to organize (e.g., `/Users/username/Downloads` or `C:\Test\Demo\Folder`)
3. Click the **"Organize"** button
4. Files will be automatically sorted into category folders within the specified directory

### Undo Last Organization

1. Click the **"Undo Last Action"** button on the home page
2. All files from the most recent organization will be restored to their original locations
3. The action history will be updated accordingly

### View History

1. Click **"History"** in the navigation bar
2. View a complete list of all file organization actions with timestamps
3. See original and new paths for each moved file

## 🏗️ Project Structure

```
file_organizer/
├── manage.py                 # Django management script
├── db.sqlite3               # SQLite database
├── file_organizer/          # Project configuration
│   ├── __init__.py
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
└── organizer/               # Main application
    ├── __init__.py
    ├── admin.py             # Admin configuration
    ├── apps.py              # App configuration
    ├── models.py            # FileAction model
    ├── views.py             # View functions
    ├── urls.py              # App URL patterns
    ├── forms.py             # FolderPathForm
    ├── tests.py             # Unit tests
    ├── migrations/          # Database migrations
    └── templates/           # HTML templates
        └── organizer/
            ├── base.html    # Base template
            ├── index.html   # Home page
            ├── result.html  # Organization results
            ├── history.html # Action history
            └── undo.html    # Undo confirmation
```

## 🗄️ Database Schema

### FileAction Model

| Field | Type | Description |
|-------|------|-------------|
| `id` | BigAutoField | Primary key (auto-generated) |
| `original_path` | TextField | Original file location before organization |
| `new_path` | TextField | New file location after organization |
| `action_type` | CharField | Type of action (default: 'move') |
| `timestamp` | DateTimeField | When the action was performed (auto-added) |

## 🎨 Technologies Used

- **Backend**: Django 5.2.7
- **Frontend**: Bootstrap 5 (via django-bootstrap5)
- **Database**: SQLite3
- **Python Libraries**: os, shutil (for file operations)

## ⚙️ Configuration

### Key Settings (settings.py)

- **DEBUG**: Set to `True` for development (change to `False` in production)
- **ALLOWED_HOSTS**: Configure for production deployment
- **SECRET_KEY**: Change the secret key for production use
- **DATABASES**: Currently using SQLite (can be changed to PostgreSQL/MySQL)

## 🛡️ Security Considerations

⚠️ **Important**: Before deploying to production:

1. Change `DEBUG = False` in settings.py
2. Generate a new `SECRET_KEY`
3. Update `ALLOWED_HOSTS` with your domain
4. Use environment variables for sensitive data
5. Configure proper database (PostgreSQL recommended)
6. Set up static files serving
7. Validate and sanitize folder paths to prevent directory traversal attacks

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the MIT License.

## 📧 Contact

For issues, questions, or suggestions, please open an issue in the repository.

## 🙏 Acknowledgments

- Built with Django framework
- Styled with Bootstrap 5
- Icon emoji from Unicode Consortium

---

**Note**: Always backup important files before organizing them. While the undo feature exists, it's best to be cautious with file operations.
