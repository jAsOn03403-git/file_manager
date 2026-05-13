from pathlib import Path
import shutil
import json


BASE_DIR = Path(__file__).parent
suffix_path = BASE_DIR / "suffix_map.json"
categories_path = BASE_DIR / "categories.json"

class InvalidSelectionError(Exception):
    pass

def read_suffix_map():
    with open(suffix_path, "r") as file:
        suffix_map = json.load(file)
    return suffix_map

def read_created_categories():
    with open(categories_path,"r") as file:
        categories = json.load(file)
        return categories

def folder_select():
    folder = Path(input("Paste the path:"))
    return folder

def scan_file(folder):
    suffix_count ={}
    file_list = []
    file_count = 0
    for file in folder.iterdir():
        if file.is_file():
            suffix = file.suffix.lower()
            file_count += 1
            file_list.append(file)
            if suffix not in suffix_count:
                suffix_count[suffix] = 1
            else:
                suffix_count[suffix] += 1
    return file_list,file_count,suffix_count


def classify_suffix(file_list,suffix_map,categories):
    result = {}

    def assign_category(category,file,result_dict):
        if category not in result_dict:
            result_dict[category] = []
        result_dict[category].append(file)
    

    def handle_unknown_suffix(file):
        while True:
                try:
                    suffix = file.suffix.lower()
                    selection = int(input(f"select operation for the unknown suffix '{suffix}': 1.Add to exsisting category 2.Create a new category and add the suffix 3.Add to Others(a folder in this folder)"))
                    if selection == 1:
                        for num,cate in enumerate(categories,start=1):
                            print(f"{num}.{cate}")
                        unknown = categories[int(input("select category:"))-1]
                        assign_category(unknown,file,result)
                    elif selection == 2:
                        new_category = input("Enter the new category name:")
                        categories.append(new_category)
                        assign_category(new_category,file,result)
                        unknown = categories[-1]
                    elif selection == 3 and "Others" not in categories:
                        categories.append("Others")
                        assign_category("Others",file,result)
                        unknown = "Others"
                    elif selection == 3:
                        assign_category("Others",file,result)
                        unknown = "Others"
                    else:
                        raise InvalidSelectionError
                    suffix_map[suffix] = unknown
                    break
                    
                except ValueError:
                    print("Invalid value,please try again")
                    continue
                except IndexError:
                    print("Invalid value,please try again")
                    continue
                except InvalidSelectionError:
                    print("Invalid selection, please try again")
                    continue
            
    
    for file in file_list:
        suffix = file.suffix.lower()
        if suffix in suffix_map:
            suffix = file.suffix.lower()
            assign_category(suffix_map[suffix],file,result)

        else:
            handle_unknown_suffix(file)
    return result


def display_preview(result,file_count):
    cate_count = 0
    for cate in result.keys():
        cate_count += 1
        print(cate,":")
        for file in result[cate]:
            print(" ",file)
    print(f"Moving {file_count} files")
    print(f"Creating {cate_count} folders")

def final_check():
    while True:
        try:
            check = int(input("Are you sure to do this?(1.yes,2.no)"))
            if check == 1:
                return True
            elif check == 2:
                print("cancelled")
                return None
            else:
                raise InvalidSelectionError
        except ValueError:
            print("Invalid Value")
            continue
        except InvalidSelectionError:
            print("Invalid selection")
            continue

def execute(result,folder):
    for cate in result.keys():
        result_folder = folder/cate
        result_folder.mkdir(exist_ok = True)
        for file in result[cate]:
            shutil.move(file,result_folder)
    print("Successfully Executed")

def save_data(categories,suffix_map):
    with open(categories_path,"w") as file:
        json.dump(categories,file,indent = 4)
    with open(suffix_path,"w") as file:
        json.dump(suffix_map,file,indent = 4)

def main():
    suffix_map = read_suffix_map()
    categories = read_created_categories()
    folder = folder_select()
    file_list , file_count , suffix_count = scan_file(folder)
    result = classify_suffix(file_list,suffix_map,categories)
    display_preview(result,file_count)
    if not final_check():
        return None
    else:
        execute(result,folder)
    save_data(categories,suffix_map)

if __name__ == "__main__":
    main()





    