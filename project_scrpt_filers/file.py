import os 
import shutil

PATH_TO_SORT = 'C:\\Users\\Computer\\Downloads'

all_items = os.listdir(PATH_TO_SORT)

for items in all_items:
    item_full_path = os.path.join(PATH_TO_SORT,items)
    
    
    #опрделяем что файл является файлом а не папкой
    if  os.path.isfile(item_full_path):
        try:
            extension = items.split('.')[-1].lower()
            #определяем в какую папку положить
            target_folder =''
            
            if extension in ['jpg', 'jpeg', 'png', 'gif', 'bmp']:
                target_folder = 'Images'
            elif extension in ['pdf', 'docx', 'doc', 'txt', 'xlsx','svg']:
                target_folder = 'Documents' 
            elif extension in ['zip', 'rar', '7z']:
                target_folder = 'Archives'
            else:
                target_folder = 'Other'
            
            #собираем путь к целевой папке 
            target_folder_path = os.path.join(PATH_TO_SORT,target_folder)
            
            #проверяем существует ли папка если нет тогда создаем 
            if not os.path.exists(target_folder_path):
                os.makedirs(target_folder_path)
                print(f"Папка создана {target_folder}")
            
            #перемещаем файл используя shutil.move 
            
            shutil.move(item_full_path,target_folder_path)
            print(f"Файл '{items}' перемещен в папку '{target_folder}'")
            
        except Exception as e:
            print(f"Не удалось обработать файл {items}.Ошибка:{e}")
print("\n Сортировка завершена")

#print(all_items)
