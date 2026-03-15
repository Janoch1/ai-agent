from functions.get_files_info import get_files_info


try:


    get_files_info("calculator", "../")

except Exception as e:
    print(e)