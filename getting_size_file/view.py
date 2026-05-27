from service import GetFiles
def get_user_input(path:str):
    """
    it gives the path ,if it is valid 
    (and then the another fucnction(service.GetFiles.searching_files)
    get all the files with thier sizes in a list[tuple] )
    and return it here 
    sorted_files=sorted(files,key=lambda x :x[x],reverse=True) sorting the file with size
    filters_file=list(filter(lambda x: x[1] >10000,sorted_files))filter the file 
    and at the end it returns and prints all the file with their index name size wich are leas than 10000  

      Args:
        path (str): The directory path to search for files.

    Returns:
        None if successful, otherwise an error message string.
    
    Raises:
        ValueError: If the provided path is not a directory or doesn't exist.
    """
    files:list[tuple[str,int]]=GetFiles.searching_files(path)
    sorteded_files=sorted(files,key=lambda x :x[1],reverse=True)
    filtered_file=list(filter(lambda x: x[1] >1,sorteded_files))
   
    for  i,(name, size) in enumerate (filtered_file,start=1):
        print(f'{i}- {name} : {size / 1024:.2f} KB ')

    
user_input=input('please write a valid path : ')
get_user_input(user_input)