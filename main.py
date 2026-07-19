def line():
    print("=" * 40)

def menu_name():
    line()
    print()
    print("             To Do List")
    print()
    line()


tasks = []
def main_print():
    for i in range(len(tasks)):
        print(i + 1, ".", tasks[i])


def add_tasks():# add task number 1
    task = input("Enter The Tasks Name : ")
    tasks.append(task)
    main_print()
    back = input("Do You Wanna Run It Back?(y/n) : ")
    if back == "y":
        add_tasks()
    elif back == "n":
        print("Goin' Back ")
        print()
        main()
    else:
        print("**Invalid Request**")
        print()
        print ("**Try Again**")
        main()

def remove_tasks():#number 3
    task = input("Enter The Task Name You Wanna Remove : ")
    tasks.remove(task)
    
def whole():
    menu_name()
    print()
    print()
    print()
    print("1.Add Tasks")
    print()
    print()
    print("2.Show Tasks")
    print()
    print()
    print("3.Remove Tasks")
    print()
    print()
    print("4.Exit")

def choice_section():
    choice =input("Choose Action : ")  
    if choice == "1":
        line()
        print("Add Tasks")
        line()
        print()
        print()
        add_tasks()
    elif choice == "2":
        line()
        print("Show Tasks")
        line()
        print()
        print()
        main_print()
        back =input("Wanna Go Back? : ")
        if back =="y":
            print()
            main()
        else:
            print("**Invalid Request**")
            print()
            print()
            main()

    elif choice == "3":
        line()
        print("Remove Tasks")
        line()
        print()
        print()
        main_print()
        print()
        remove_tasks()
        print()
        main_print()
        opt =input("Do You Want To Run It Again?(y/n)  " )
        while opt == "y":
            print()
            main_print()
            print()
            remove_tasks()
            main_print()
            opt = input("Do You Want To Run It Again?(y/n)  " )
        if opt == "n":
            print()
            print("Goin' Back ")
            print()
            print()
            main()
        else:
            print()
            print("**Invalid Request**")
            print()
            print()
            main()

    elif choice == "4":
        print()
        print()
        print("Thanks For Using My Programme")

    else:
        print()
        print()
        print("**Please Choose From The Option Given On The Top**")
        print()
        print()
        main()



          

def main():
    whole()
    print()
    print()
    choice_section()

main()


