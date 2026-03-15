from functions.get_file_content import get_file_content

test1 = get_file_content("calculator", "main.py")
print(test1)

test2 = get_file_content("calculator", "/bin/cat")
print(test2)

