import sqlite3
import getmac
from time import strftime
from datetime import datetime,timedelta
import gc
from tkinter import messagebox
#from login import login_window

def Check_Subscription():
            try:
                MAC=getmac.get_mac_address()
                conn=sqlite3.connect(r'C:\ProgramData\Windows Secret Data.db')
                cursor=conn.cursor()
                cursor.execute("SELECT Subscription,Till_Date FROM devicemac WHERE MAC=?",(MAC,))
                Subs_Data=cursor.fetchall()
                a=0
                Subs_Detail=[]
                for i in Subs_Data:
                     Subs_Detail.append(Subs_Data[a])
                     a=a+1      

                Subs_Detail = [item for sublist in Subs_Detail for item in sublist]
                Current_Date=datetime.now()

                conn.close()
                
                # It is actual condition
                #if datetime.strptime(Subs_Detail[1], '%Y-%m-%d %H:%M:%S.%f') >= Current_Date:
                #To check all functions
                if False:
                    gc.collect()
                    return False,Subs_Detail[0]
                else:
                    gc.collect()
                    return True
            except Exception as es:
                    conn.close()
                    messagebox.showerror("Error",f"Due To:{str(es)}")    
            




if __name__== "__main__":
    Check_Subscription()

