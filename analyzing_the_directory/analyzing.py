import os
from collections import defaultdict, Counter


class AnalazingSpecificFolder:

    def __init__(self,path_input:str):
        self.analysis_result={'extentions':dict()
                              ,'large_files':list()
                                , 'duplicte_file':set()
                                , 'folder_size':dict()}
        self.list_all_files=list()
        self.path_input=path_input

    def get_files(self)->list[str]:#extracing the whole of the files in the directory
    
        for root,dirs,files in os.walk(self.path_input):
            for file in files:
                if not file.endswith('.Crwl'):
                    whole_path=os.path.join(root,file)
                    self.list_all_files.append(whole_path)
    
    def amount_of_extension(self:dict)->dict[dict[str,int]]:
        extentions:list[str]=[os.path.splitext(file)[1] for file in self.list_all_files]
        

        self.analysis_result['extentions']=dict(Counter(extentions))
        print(self.analysis_result)
    

        

    def duplicate_exentions(self):
        name_dict=defaultdict(list)
        for file in self.list_all_files:
            file_name=os.path.basename(file)    
            name_dict[file_name].append(file)
        
        duplicate_files={name for name,path in name_dict.items() if len (path)>1}
        self.analysis_result['duplicte_file']=duplicate_files

        
    

    def large_files(self,size_limit_mb=100):
        for file in self.list_all_files:
            try:
                size=os.path.getsize(file)
                if size > size_limit_mb * 1024 * 1024:
                    self.analysis_result['large_files'].append((file, round(size / (1024*1024), 2)))
            except Exception as e:
                continue

        print(self.analysis_result)
        
          
path_input=input('please input a valuble path: ')
object=AnalazingSpecificFolder(path_input)

object.get_files()
object.amount_of_extension()
#\object.duplicate_exentions()
#object.large_files()
