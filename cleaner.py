import os
import shutil

def organize_folder():
    # Hozirgi papka manzilini olish
    current_dir = os.getcwd()
    
    # Fayl turlari bo'yicha papka nomlari
    directories = {
        "HTML_Projects": [".html", ".htm"],
        "Python_Scripts": [".py"],
        "Images": [".png", ".jpg", ".jpeg", ".gif"],
        "Videos": [".mp4", ".webm", ".avi"],
        "JS_Files": [".js"]
    }

    print("Tartiblash boshlandi...")

    for filename in os.listdir(current_dir):
        # Skriptning o'zini ko'chirib yubormaslik uchun
        if filename == "cleaner.py":
            continue

        filepath = os.path.join(current_dir, filename)

        # Agar bu fayl bo'lsa (papka bo'lmasa)
        if os.path.isfile(filepath):
            file_ext = os.path.splitext(filename)[1].lower()
            
            for folder, extensions in directories.items():
                if file_ext in extensions:
                    # Papka bo'lmasa, yaratamiz
                    if not os.path.exists(folder):
                        os.makedirs(folder)
                    
                    # Faylni ko'chiramiz
                    shutil.move(filepath, os.path.join(folder, filename))
                    print(f"Ko'chirildi: {filename} -> {folder}")

    print("\nBajarildi! Papkangiz endi toza.")

if __name__ == "__main__":
    organize_folder()
    input("\nYopish uchun Enter bosing...")