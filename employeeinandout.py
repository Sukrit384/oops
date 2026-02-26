class employee:
    def __init__(self):
        print("Employee is created")

    def __del__(self):
        print("destructor is called")

def Create_object():
    print("Making object")
    obj = employee()
    print("Function end...")
    return obj

print("calling create_obj() function")
obj = Create_object()
print("Program End...")