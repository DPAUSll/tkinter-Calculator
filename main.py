from tkinter import *
from tkinter import ttk

import customtkinter as ctk
from customtkinter import *

#Dark mode
ctk.set_appearance_mode('dark')

#Cores para definir oq eu quiser

cor1 = '#242222'
cor2 = '#f7f7f7'
cor3 = "#2a3c53" 
cor4 = "#831010"
cor5 = "#35353A"
cor6 = "#9c6b00"

#Config da abertura do app

janela =ctk.CTk()
janela.title('Calculator')
janela.geometry('264x268')
janela.iconbitmap(r"C:\Users\PcVIP\Documents\Calc\icon.ico")
janela.resizable(False, False)
janela.config(bg=cor1)

#Tela do resultado +/-

Frame_tela = Frame(janela, width=268, height=65, bg=cor3)
Frame_tela.grid(row=0, column=0)

#Parte das teclas

Frame_key = Frame(janela, width=268, height=270, bg=cor1)
Frame_key.grid(row=1, column=0)

#variavel - todos os valores

todos_valores = ''

valor_texto = StringVar()

#função

def entrar_valores(event):
    
    global todos_valores

    todos_valores = todos_valores + str(event)

    resultado = eval('9/9')

    #Passando resultado para a tela
    valor_texto.set(todos_valores)

#função pra calcular   

def calcular():
    global todos_valores
    resultado = eval(todos_valores)

    valor_texto.set(str(resultado)) 
     


#função pra limpar tela

def limpar_tela():
    global todos_valores
    todos_valores =''
    valor_texto.set('')    

#Label (Real tela de resultado) 

app_label = Label(Frame_tela, textvariable=valor_texto, width=16, height=2, padx=7, relief=FLAT, anchor='e', justify=RIGHT, font=('Ivy 20 '), bg=cor3, fg=cor2)
app_label.place(x=0, y=0)

#Botões

b1 = Button(Frame_key, command=limpar_tela, text='Clear', height=2, bg=cor4, fg=cor2, font=('Iyv 9 bold'), relief=FLAT, overrelief=SOLID)
b1.place(x=0, width=132, y=0)

b2 = Button(Frame_key, command=lambda:entrar_valores('%'), text='%', width=8, height=2, bg=cor6, fg=cor2, font=('ivy 9 bold'), relief=FLAT, overrelief=SOLID)
b2.place(x=132, y=0)

b3 = Button(Frame_key, command=lambda:entrar_valores('/'), text='/', width=8, height=2, bg=cor6, fg=cor2, font=('ivy 9 bold'), relief=FLAT, overrelief=SOLID)
b3.place(x=198, y=0)

b4 = Button(Frame_key, command=lambda:entrar_valores('7'), text='7', width=8, height=2, bg=cor5, fg=cor2, font=('Iyv 9 bold'), relief=FLAT, overrelief=SOLID)
b4.place(x=0, y=41)

b5 = Button(Frame_key, command=lambda:entrar_valores('8'), text='8', width=8, height=2, bg=cor5, fg=cor2, font=('ivy 9 bold'), relief=FLAT, overrelief=SOLID)
b5.place(x=66, y=41)

b8 = Button(Frame_key, command=lambda:entrar_valores('9'), text='9', width=8, height=2, bg=cor5, fg=cor2, font=('ivy 9 bold'), relief=FLAT, overrelief=SOLID)
b8.place(x=132, y=41)

b9 = Button(Frame_key, command=lambda:entrar_valores('*'), text='X', width=8, height=2, bg=cor6, fg=cor2, font=('ivy 9 bold'), relief=FLAT, overrelief=SOLID)
b9.place(x=198, y=41)

b10 = Button(Frame_key, command=lambda:entrar_valores('4'), text='4', width=8, height=2, bg=cor5, fg=cor2, font=('Iyv 9 bold'), relief=FLAT, overrelief=SOLID)
b10.place(x=0, y=82)

b11 = Button(Frame_key, command=lambda:entrar_valores('5'), text='5', width=8, height=2, bg=cor5, fg=cor2, font=('ivy 9 bold'), relief=FLAT, overrelief=SOLID)
b11.place(x=66, y=82)

b12 = Button(Frame_key, command=lambda:entrar_valores('6'), text='6', width=8, height=2, bg=cor5, fg=cor2, font=('ivy 9 bold'), relief=FLAT, overrelief=SOLID)
b12.place(x=132, y=82)

b13 = Button(Frame_key, command=lambda:entrar_valores('-'), text='-', width=8, height=2, bg=cor6, fg=cor2, font=('ivy 9 bold'), relief=FLAT, overrelief=SOLID)
b13.place(x=198, y=82)

b14 = Button(Frame_key, command=lambda:entrar_valores('1'), text='1', width=8, height=2, bg=cor5, fg=cor2, font=('Iyv 9 bold'), relief=FLAT, overrelief=SOLID)
b14.place(x=0, y=123)

b15 = Button(Frame_key, command=lambda:entrar_valores('2'), text='2', width=8, height=2, bg=cor5, fg=cor2, font=('ivy 9 bold'), relief=FLAT, overrelief=SOLID)
b15.place(x=66, y=123)

b16 = Button(Frame_key, command=lambda:entrar_valores('3'), text='3', width=8, height=2, bg=cor5, fg=cor2, font=('ivy 9 bold'), relief=FLAT, overrelief=SOLID)
b16.place(x=132, y=123)

b17 = Button(Frame_key, command=lambda:entrar_valores('+'), text='+', width=8, height=2, bg=cor6, fg=cor2, font=('ivy 9 bold'), relief=FLAT, overrelief=SOLID)
b17.place(x=198, y=123)

b18 = Button(Frame_key, command=lambda:entrar_valores('0'), text='0', height=2, bg=cor5, fg=cor2, font=('Iyv 9 bold'), relief=FLAT, overrelief=SOLID)
b18.place(x=0, width=132, y=164)

b19 = Button(Frame_key, command=lambda:entrar_valores('.'), text='.', width=8, height=2, bg=cor5, fg=cor2, font=('ivy 9 bold'), relief=FLAT, overrelief=SOLID)
b19.place(x=132, y=164)

b20 = Button(Frame_key, command= calcular, text='=', width=8, height=2, bg=cor6, fg=cor2, font=('ivy 9 bold'), relief=FLAT, overrelief=SOLID)
b20.place(x=198, y=164)


janela.mainloop()