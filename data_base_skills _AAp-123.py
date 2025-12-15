# ========================================================
# --- date base --- SQLite => create skills App part 1 ---
# ========================================================

import sqlite3 

db = sqlite3.connect("c:/ahmed/Aap.db")

cr = db.cursor()

def commit_and_close ():
    """commit changes and connection to database"""
    db.commit()

    db.close()

    print("connection to data base is closed")

# my user id
uid = 2

input_massage = """
what do you want to do ?
"s" => show all skill
"a" => add new skill
"d" => delete A skill
"u" => update A skill
"q" => Quite the App
choose option :  
"""

choise = input (input_massage ).strip().lower()

commend_massage = ["s" , "a" , "d" , "u" , "q"]

def show_all_skill() : 

    cr.execute(f"select * from skills where user_ID = '{uid}'")

    skills = cr.fetchall()

    print(f"you have {len(skills)} rows in database")

    if len(skills) != 0 :

        print("\nshowing skills with progress: \n")

        for skill in skills :

            print(f"skill name => '{skill[0]}' ," , end=" " )
            print(f"progress => '{skill[1]}'%")
    
    else:

        print("not found skill to show")

    commit_and_close ()

def add_new_skill() : 

    sn = input ("write the skill name :").strip().capitalize()

    cr.execute(f"select name from skills where name = '{sn}' and user_ID = '{uid}'")

    result = cr.fetchone()

    print(f"{result}")

    if result == None : 

        print("skill is not exists you can adde it")    

        prog = input("enter the skill progress : ").strip()

        cr.execute(f"INSERT INTO skills (name , progress , user_ID) values ('{sn}' , '{prog}' , '{uid}')")
        
        print(f"skill '{sn}' is added")


    else : 

        print("you can not adde it , but you can update the progress , to update it enter :'u' , to close enter: 'q'")

        choise = input("enter your choise : ").strip().lower()

        if choise == "u" :

            new_prog = input("enter the new progress to skill")

            cr.execute(f"update skills set progress = '{new_prog}' where name = '{sn}' and user_ID = '{uid}' ")

            print("skill is update")

        elif choise == "q" :

           cr.close() 

        else : 

            print("wrong choise")    

    commit_and_close ()

def delete_skill ():

    sn = input ("write the skill to delete").strip().capitalize()

    cr.execute(f"delete from skills where name = '{sn}' and user_ID = '{uid}'")

    print(f"skill {sn} is delete")

    commit_and_close ()

def update_skill ():

    sn =  input ("write the skill to update").strip().capitalize()

    prog = input("enter the new skill progress").strip()

    cr.execute(f"update skills set progress = '{prog}' where name = '{sn}' and user_ID = '{uid}' ")

    print("skill is update")

    commit_and_close ()         

if choise in commend_massage : 

    if choise == "s" :

        show_all_skill()

    elif choise == "a" :

        add_new_skill()

    elif choise == "d" :

        delete_skill ()

    elif choise == "u" :

        update_skill()

    else:

        print("App is closed")

        commit_and_close        


else :
    
    print(f"the choise '{choise}' is not found")    