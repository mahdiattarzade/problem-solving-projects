import os

class GetFiles:

    @staticmethod
    def searching_files(path):

        files=[]
        path = path.strip() 
        try:
            gotten_info=os.listdir(path)

            for info in gotten_info :
                full_path=os.path.join(path,info)
                if os.path.isfile(full_path):
                    size_file=os.path.getsize(full_path)
                    files.append((info,size_file))

            return files
        except FileNotFoundError:
            return f'Error: directory{path} not found'
        
        except OSError as e:

            return f'OSError:{e}'
        
        except Exception as e:
            
            return f'Error:{e}'




                

    


            
    
    


        
