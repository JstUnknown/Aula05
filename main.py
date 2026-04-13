import sys
import time
import os
import shutil

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler 

from_dir="pastaD"
to_dir="pastaI"

dir_tree={
    "Imagens_files":[".jpg",".jpeg",".gif",".png",".avif",".webpeg"],
    "Documentos_files":[".doc",".pptx",".pdf",".docx"]
}
class FileMovimentHandler(FileSystemEventHandler):
    def on_created(self,event):
        name, ext = os.path.splitext(event.src_path)
        time.sleep(1)
        for key,value in  dir_tree.items():
            time.sleep(1)
            for ext in value:
                file_name= os.path.basename(event.src_path)
                print("baixando..."+file_name)
                path1=from_dir + "/"+file_name
                path2=to_dir + "/"+key
                path3=to_dir + "/"+key + "/"+file_name
                if os.path.exists(path2):
                    print("movendo..."+file_name)
                    shutil.move(path1,path3)
                    time.sleep(1)
                else:
                    os.makedirs(path2)
                    print("movendo..."+file_name)
                    shutil.move(path1,path3)
                    time.sleep(1)
event_handler=FileMovimentHandler()
observer=Observer()
observer.schedule(event_handler,from_dir,recursive=True)
observer.start()

try:
    while True:
        time.sleep(2)
        print("executando...") 
except KeyboardInterrupt:
    print("Interrompido")
    observer.stop()
