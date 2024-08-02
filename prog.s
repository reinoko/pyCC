default rel
global main: function

SECTION .text   align=1 exec
main:
        push	rbp
        mov	rbp, rsp
        mov     dword [rbp-0H], 25
        mov     eax, 69
	pop     rbp
	ret 
