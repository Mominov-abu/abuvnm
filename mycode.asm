            
            
;org 100h
;mov al,25  
;mov bl,30
;add al,bl

;mov a, al

;ret          
;a db ?        
     

;mov al, a
;mov bl, b
;add al, bl      

;mov x, al    
             
;mov al, c
;mov bl, d
;sub al, bl 

;mul x 
;mov y, al
;al da al * a

;ret 
;a db 5
;b db 6
;c db 10
;d db 2          
;x db ?    
;y db ?       


;1. y = a + ( b - c ) * d 
            
;org 100h

;mov al, b     
;sub al, c      
;imul d         
;add al, a      
;mov y, al      

;ret

;a db 10
;b db 6
;c db 4
;d db 2
;y db ?    

;2. y = ( a + b ) * ( b - c )( a - d ) + b
org 100h


mov ax, a
add ax, b       
mov bx, ax      

mov ax, b
sub ax, c       
mov cx, ax     

mov ax, a
sub ax, d     

imul bx        
imul cx         

add ax, b       
mov y, ax    

ret

a dw 10
b dw 6
c dw 4
d dw 2
y dw ? 