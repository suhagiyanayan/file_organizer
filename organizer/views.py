from django.shortcuts import render, redirect
import os
import shutil
from .forms import FolderPathForm
from .models import FileAction
from django.contrib import messages

# Create your views here.
FILE_CATEGORIES = {
    "Documents": [
        ".pdf",
        ".docx",
        ".txt",
        ".xlsx",
        ".doc",
        ".pptx",
        ".ppt",
        ".odt",
        ".ods",
        ".odp",
        ".rtf",
        ".tex",
        ".csv",
    ],
    "Images": [
        ".jpg",
        ".jpeg",
        ".png",
        ".gif",
        ".bmp",
        ".svg",
        ".webp",
        ".tiff",
        ".ico",
        ".heic",
        ".raw",
    ],
    "Videos": [
        ".mp4",
        ".avi",
        ".mov",
        ".mkv",
        ".flv",
        ".wmv",
        ".webm",
        ".m4v",
        ".mpeg",
        ".mpg",
        ".3gp",
    ],
    "Music": [
        ".mp3",
        ".wav",
        ".aac",
        ".flac",
        ".ogg",
        ".wma",
        ".m4a",
        ".opus",
        ".aiff",
    ],
    "Archives": [
        ".zip",
        ".rar",
        ".tar",
        ".gz",
        ".7z",
        ".bz2",
        ".xz",
        ".tar.gz",
        ".tgz",
        ".tar.bz2",
    ],
    "Code": [
        ".py",
        ".js",
        ".java",
        ".cpp",
        ".c",
        ".html",
        ".css",
        ".php",
        ".rb",
        ".go",
        ".rs",
        ".ts",
        ".jsx",
        ".tsx",
        ".sh",
        ".bat",
        ".swift",
        ".kt",
    ],
    "Executables": [".exe", ".msi", ".apk", ".app", ".deb", ".dmg", ".rpm"],
    "Fonts": [".ttf", ".otf", ".woff", ".woff2", ".eot"],
    "Data": [".json", ".xml", ".yaml", ".yml", ".sql", ".db", ".sqlite", ".mdb"],
    "Ebooks": [".epub", ".mobi", ".azw", ".azw3"],
    "Disk Images": [".iso", ".img", ".vhd", ".vmdk"],
}


def index(request):
    if request.method == "POST":
        form = FolderPathForm(request.POST)
        if form.is_valid():
            folder_path = form.cleaned_data["folder_path"]
            if not os.path.exists(folder_path):
                messages.error(request, "The specified folder path does not exist ❌.")
                return render(request, "organizer/index.html", {"form": form})
            
            result = organize_files(folder_path)

            messages.success(request, "Files organized successfully! ✅")
            return render(
                request,
                "organizer/result.html",
                {"result": result, "path": folder_path},
            )
    else:
        form = FolderPathForm()

    return render(request, "organizer/index.html", {"form": form})

def organize_files(folder_path):
    result = {}
    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        if os.path.isfile(file_path):
            ext = os.path.splitext(file_name)[1].lower()
            moved = False

            for category, extensions in FILE_CATEGORIES.items():
                if ext in extensions:
                    category_folder = os.path.join(folder_path, category)
                    os.makedirs(category_folder, exist_ok=True)
                    new_path = os.path.join(category_folder, file_name)
                    shutil.move(file_path, new_path)

                    FileAction.objects.create(
                        original_path=file_path,
                        new_path=new_path,
                        action_type="move",
                    )

                    result[file_name] = category
                    moved = True
                    break

            if not moved:
                others_folder = os.path.join(folder_path, "Others")
                os.makedirs(others_folder, exist_ok=True)
                new_path = os.path.join(others_folder, file_name)
                shutil.move(file_path, new_path)

                FileAction.objects.create(
                    original_path=file_path,
                    new_path=new_path,
                    action_type="move",
                )

                result[file_name] = "Others"

    return result

def undo_last(request):
    actions = FileAction.objects.all().order_by('-timestamp')
    if not actions.exists():
        messages.warning(request, "No actions to undo ⚠️.")
        return redirect("/")

    undone_files = []
    for action in actions:
        if os.path.exists(action.new_path):
            os.makedirs(os.path.dirname(action.original_path), exist_ok=True)
            shutil.move(action.new_path, action.original_path)
            undone_files.append(os.path.basename(action.original_path))
            action.delete()

    messages.success(request, "Undo successful! ✅. Files restored")
    return render(request, "organizer/undo.html", {"undone_files": undone_files})

def history(request):
    actions = FileAction.objects.all().order_by('-timestamp')
    return render(request, "organizer/history.html", {"actions": actions})