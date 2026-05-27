import os
from collections import namedtuple,defaultdict
import datetime

class DirectoryAnalyzer:
    def __init__(self,path:str):
        '''initialize with two attributes first is the path and self.all_list_files, which 
        stores all the files later'''
        self.path:str=path
        self.all_list_files:list=list()
    
    def get_files(self:str)->list[str]:
        '''
        try:
        finding all the files with os.walk(path)in all the directories 
        then we create their full path with os.path.join(root,file)
        at the end all of them are stored in the list 
         exception:
         it return an error if there is no valid file
        '''

        try:
            for root,dirs,files in os.walk(self.path):
                for file in files:
                    full_path=os.path.join(root,file)
                    self.all_list_files.append(full_path)

        
        except FileNotFoundError:
            return f'Error: directory{self.path} not found'
    
class AdvancedAnalyzer(DirectoryAnalyzer):
    def __init__(self, path):
        super().__init__(path)
        '''this in inherited from DirectoryAnalyzer class 
         initialize with a defultdict '''
        self.type_files=defaultdict(list)
        
    def category_by_extensions(self:list)->dict[list[tuple]]:
        '''
        first, we iterate into the list:
        extension=(txt,.py,.png,etc...)
        base_name=the name of file
        size_file=int,
        time_stamp=it gets the time but it is not readable
        last_modified=it is readanle(2025-08-26 11:37:48.825429
        at the end , all of them are stored in a dictionary(defultdit(list)))
        dict[list(tuple)]
        '''

        for file in self.all_list_files:
            extension=os.path.splitext(file)[1]
            base_name=os.path.basename(file)
            size_file=os.path.getsize(file)
            time_stamp_file=os.path.getatime(file)
            last_modifid=datetime.datetime.fromtimestamp(time_stamp_file)

            self.type_files[extension].append((base_name,size_file,last_modifid))
             
    
    def summery(self):
        result=[]
        for ext,items in self.type_files.items():
            count=len(items)
            total_size=sum(size for _,size,_ in items)
            last_modified=max(mod for _,_,mod in items)
            result.append(f'extension:{ext},count:{count},total_size:{total_size},last_modified:{last_modified}')
        return result

         
def proccess():
    path='/home/mahdi/Desktop/'
    analyzer=AdvancedAnalyzer(path)
    analyzer.get_files()    
    analyzer.category_by_extensions()
    return analyzer.summery()
   

a=proccess()
print(a)
#---------------------------------------------------------
import os
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import List, Dict

@dataclass
class FileInfo:
    name: str
    size: int
    last_modified: datetime

class DirectoryAnalyzer:
    def __init__(self, path: str) -> None:
        self.path: Path = Path(path)
        self.all_files: List[Path] = []

    def get_files(self) -> List[Path]:
        """Recursively collect all files under the directory"""
        if not self.path.exists():
            raise FileNotFoundError(f"Directory '{self.path}' not found")
        
        for root, _, files in os.walk(self.path):
            for file in files:
                self.all_files.append(Path(root) / file)
        return self.all_files

class AdvancedAnalyzer(DirectoryAnalyzer):
    def __init__(self, path: str) -> None:
        super().__init__(path)
        self.files_by_extension: Dict[str, List[FileInfo]] = defaultdict(list)

    def categorize_by_extension(self) -> Dict[str, List[FileInfo]]:
        """Categorize files by their extension with size and last modified info"""
        for file_path in self.all_files:
            try:
                stat = file_path.stat()
            except FileNotFoundError:
                continue  # Skip files that were removed during processing

            ext = file_path.suffix.lower()
            info = FileInfo(
                name=file_path.name,
                size=stat.st_size,
                last_modified=datetime.fromtimestamp(stat.st_mtime)  # actual last modified
            )
            self.files_by_extension[ext].append(info)
        return self.files_by_extension

    def summary(self) -> List[str]:
        """Return a summary report of files grouped by extension"""
        result = []
        for ext, files in self.files_by_extension.items():
            count = len(files)
            total_size = sum(f.size for f in files)
            last_modified = max(f.last_modified for f in files)
            result.append(
                f"Extension: {ext or '[no_ext]'}, Count: {count}, Total Size: {total_size}, Last Modified: {last_modified}"
            )
        return result

def process(path: str) -> List[str]:
    analyzer = AdvancedAnalyzer(path)
    analyzer.get_files()
    analyzer.categorize_by_extension()
    return analyzer.summary()

if __name__ == "__main__":
    path_to_analyze = "/home/mahdi/Desktop"
    report = process(path_to_analyze)
    for line in report:
        print(line)


import os
from collections import defaultdict, namedtuple
from datetime import datetime

# یک تاپل برای نگه داشتن اطلاعات فایل
FileInfo = namedtuple('FileInfo', ['name', 'size', 'modified_time'])

class DirectoryAnalyzer:
    """کلاس پایه برای تحلیل دایرکتوری"""
    def __init__(self, path):
        if not os.path.exists(path):
            raise ValueError(f"Path {path} does not exist!")
        self.path = path
        self.files = []  # لیستی از FileInfo

    def scan_files(self):
        """خواندن فایل‌ها از دایرکتوری و ذخیره اطلاعات"""
        for root, dirs, filenames in os.walk(self.path):
            for fname in filenames:
                full_path = os.path.join(root, fname)
                stats = os.stat(full_path)
                file_info = FileInfo(
                    name=fname,
                    size=stats.st_size,
                    modified_time=datetime.fromtimestamp(stats.st_mtime)
                )
                self.files.append(file_info)

class AdvancedAnalyzer(DirectoryAnalyzer):
    """کلاس فرزند برای تحلیل پیشرفته با استفاده از دیکشنری و collections"""
    def __init__(self, path):
        super().__init__(path)
        self.file_types = defaultdict(list)  # دیکشنری با لیست برای هر نوع فایل

    def categorize_by_extension(self):
        """فایل‌ها را بر اساس پسوند دسته‌بندی می‌کند"""
        for f in self.files:
            ext = os.path.splitext(f.name)[1] or 'no_extension'
            self.file_types[ext].append(f)

    def summary(self):
        """خلاصه‌ای از فایل‌ها و حجم هر نوع فایل"""
        for ext, files in self.file_types.items():
            total_size = sum(f.size for f in files)
         #   print(f"Extension: {ext}, Count: {len(files)}, Total Size: {total_size} bytes")

# استفاده از برنامه
if __name__ == "__main__":
    path = "."  # مسیر جاری
    analyzer = AdvancedAnalyzer(path)
    analyzer.scan_files()
    analyzer.categorize_by_extension()
    analyzer.summary()





