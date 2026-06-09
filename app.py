import streamlit as st
import os
import shutil

st.title("🗂️ File Organizer App")

path = "."

file_types = {
    "Images": [".jpg", ".png", ".jpeg"],
    "PDFs": [".pdf"],
    "Videos": [".mp4", ".mkv"],
    "Docs": [".txt", ".docx"]
}

def organize_files(path):
    count = 0

    for folder in file_types:
        folder_path = os.path.join(path, folder)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)

    for file in os.listdir(path):
        file_path = os.path.join(path, file)

        if os.path.isfile(file_path):
            for folder, extensions in file_types.items():
                for ext in extensions:
                    if file.endswith(ext):
                        shutil.move(file_path, os.path.join(path, folder, file))
                        count += 1

    return count

if st.button("🚀 Organize Files"):
    if os.path.exists(path):
        moved = organize_files(path)
        st.success(f"✅ {moved} files organized successfully!")
    else:
        st.error("❌ Folder path not found!")