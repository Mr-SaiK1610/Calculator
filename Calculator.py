import tkinter as tk
def click(x):
    entry.insert(tk.END,x)
def clear():
    entry.delete(0,tk.END)
def calc():
    try:
        result=eval(entry.get())
        entry.delete(0,tk.END)
        entry.insert(0,result)

    except:
        entry.delete(0,tk.END)
        entry.insert(0,"Error")
root=tk.Tk()
root.title("Calculator")
root.configure(bg="lightgray")
root.resizable(False,False)
entry=tk.Entry(root,font=("Arial",20),bg="white",width=30,justify="center")
entry.grid(row=0,column=0,columnspan=4)
buttons=[
    '7','8','9','/',
    '4','5','6','*',
    '1','2','3','-',
    '0','.','=','+',
    
]
r=1
c=0
# clr=["green","purple","brown","cyan","magenta","navy","teal","maroon","lime","olive","silver","gold","coral","indigo","violet","turquoise"]
# clr_index=0
for b in buttons:
    cmd=calc if b=='=' else lambda x=b:click(x)
    tk.Button(root,text=b,command=cmd,width=5,height=2,font=("Arial",18),bg="black",fg="white").grid(row=r,column=c,padx=1,pady=1)
    c+=1
    if c==4:
        c=0
        r+=1
tk.Button(root,text='C',command=clear,width=15,height=1,font=("Arial",18),bg="red",fg="white").grid(row=r,column=0,columnspan=4)    
root.mainloop()