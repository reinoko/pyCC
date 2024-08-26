default rel
global main: function

SECTION .text   align=1 exec
extern printf
main:
        push	rbp
        mov	rbp, rsp
        sub     rsp, 64
        mov     dword [rbp-0H], 3
        mov     dword [rbp-4H], 1
        mov     eax, dword [rbp-0H]
        add     eax, 1
        mov     dword [rbp-4H], eax			
        mov     eax, dword [rbp-4H]
	leave
	ret