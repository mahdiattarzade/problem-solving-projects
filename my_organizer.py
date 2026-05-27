import os
import shutil
FILE_FORMATS = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'],
    'Documents': ['.pdf', '.docx', '.doc', '.txt', '.pptx', '.xlsx','.csv'],
    'Videos': ['.mp4', '.mov', '.avi', '.mkv'],
    'Music': ['.mp3', '.wav', '.aac', '.flac'],
    'Archives': ['.zip', '.rar', '.tar', '.gz'],
    'Scripts': ['.py', '.js', '.html', '.css'],
    'Others': []
}
def create_folder(path):
  if not os.path.exists(path):
     os.makedirs(path)





def access(user):
        files = [file for file in os.listdir(user) if os.path.isfile(os.path.join(user, file))]
        for file in files:
            file_path=os.path.join(user,file)
            extension=os.path.splitext(file)[1].lower()
            moved=False
            for folder,extension_di in FILE_FORMATS.items():
              if extension in extension_di:
               
                foder_path=os.path.join(user,folder)
                create_folder(foder_path)
                shutil.move(file_path,folder)
                moved= True
                break
            if not moved:
                file_path1=os.path.join(user,'Others')
                create_folder(file_path)
                shutil.move(file_path,file_path1)


                
          
input_user=input('a path (folder diroctory)').rstrip()
if os.path.exists(input_user):
    access(input_user)
else:
    print('doesnt exist')