default rel
global main: function

SECTION .text   align=1 exec
main:
        push	rbp
        mov	rbp, rsp
        mov     dword [rbp-0H], 32
        mov     dword [rbp-4H], 69
        mov     dword [rbp-8H], 0
                
	mov     eax, dword [rbp-0H]
        cmp     eax, dword [rbp-4H]
        jge     ?_001
        mov     dword [rbp-8H], 1
?_001:
        mov     eax, dword [rbp-8H]
	pop     rbp
	ret