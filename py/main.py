import os 
import tkinter as tk
import threading
__path__ = os.path.dirname(os.path.abspath(__file__))
path = __path__
def scan_folders(path):
    for root, dirs, files in os.walk(path):
        for dir in dirs:
            print(os.path.join(root, dir))
        for file in files:
            print(os.path.join(root, file))
scan_folders(path)

def count_files(path):
    file_count = 0
    for root, dirs, files in os.walk(path):
        file_count += len(files)
    return file_count
print(f"Total number of files: {count_files(path)}")

def delete_empty_folders(path):
    for root, dirs, files in os.walk(path, topdown=False):
        for dir in dirs:
            dir_path = os.path.join(root, dir)
            if not os.listdir(dir_path):
                os.rmdir(dir_path)
                print(f"Deleted empty folder: {dir_path}")
delete_empty_folders(path)

def delete_duplicate_files(path):
    file_dict = {}
    for root, dirs, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)
            file_size = os.path.getsize(file_path)
            if file_size not in file_dict:
                file_dict[file_size] = [file_path]
            else:
                file_dict[file_size].append(file_path)
    for size, paths in file_dict.items():
        if len(paths) > 1:
            for path in paths[1:]:
                os.remove(path)
                print(f"Deleted duplicate file: {path}")
delete_duplicate_files(path)

def arrange_files_by_extension(path):
    for root, dirs, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)
            extension = os.path.splitext(file)[1]
            extension_folder = os.path.join(path, extension[1:])
            if not os.path.exists(extension_folder):
                os.makedirs(extension_folder)
            new_file_path = os.path.join(extension_folder, file)
            os.rename(file_path, new_file_path)
            print(f"Moved {file_path} to {new_file_path}")
arrange_files_by_extension(path)    

def report(path):
    total_files = count_files(path)
    print(f"Total number of files: {total_files}")
report(path)    

root = tk.Tk()
root.title("File Organizer")
root.geometry("600x600")
root.mainloop()
threading.Thread(target=root.mainloop).start()  
root.entry = tk.Entry(root, width=50)
root.entry.pack()
root.button = tk.Button(root, text="Scan Folders", command=lambda: scan_folders(path))
root.button.pack()
root.button = tk.Button(root, text="Count Files", command=lambda: count_files(path))
root.button.pack()
root.button = tk.Button(root, text="Delete Empty Folders", command=lambda: delete_empty_folders(path))
root.button.pack()
root.button = tk.Button(root, text="Delete Duplicate Files", command=lambda: delete_duplicate_files(path))
root.button.pack()
root.button = tk.Button(root, text="Arrange Files by Extension", command=lambda: arrange_files_by_extension(path))
root.button.pack()
root.button = tk.Button(root, text="Report", command=lambda: report(path))
root.button.pack()


root = tk.Tk()
root.title("File Organizer")
root.geometry("600x600")
root.mainloop()
threading.Thread(target=root.mainloop).start()  
root.entry = tk.Entry(root, width=50)
root.entry.insert(0, "Enter folder path here")
root.entry.pack()
root.button = tk.Button(root, text="Scan Folders", command=lambda: scan_folders(os.path))
root.button.pack()
root.button = tk.Button(root, text="Count Files", command=lambda: count_files(path))
root.button.pack()
root.button = tk.Button(root, text="Delete Empty Folders", command=lambda: delete_empty_folders(path))
root.button.pack()
root.button = tk.Button(root, text="Delete Duplicate Files", command=lambda: delete_duplicate_files(path))
root.button.pack()
root.button = tk.Button(root, text="Arrange Files by Extension", command=lambda: arrange_files_by_extension(path))
root.button.pack()
root.button = tk.Button(root, text="Report", command=lambda: report(path))
root.button.pack()
def main():
    path = root.entry.get()
    scan_folders(path)
    count_files(path)
    delete_empty_folders(path)
    delete_duplicate_files(path)
    arrange_files_by_extension(path)
    report(path)
if __name__ == "__main__":    main()