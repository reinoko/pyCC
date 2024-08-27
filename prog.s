default rel
global main: function

SECTION .text   align=1 exec
extern printf
main:
        push	rbp
        mov	rbp, rsp
        sub     rsp, 64
        mov     dword [rbp-0H], 1
        mov     dword [rbp-4H], 206925H
        mov     byte [rbp-1H], 0
        mov     esi, dword [rbp-0H]
        lea     rdi, [rbp-4H]
        mov     eax, 0
        call    printf
        mov     eax, dword [rbp-0H]
        add     eax, 68
        mov     dword [rbp-0H], eax			
        mov     esi, dword [rbp-0H]
        lea     rdi, [rbp-4H]
        mov     eax, 0
        call    printf
        mov     eax, 0
	leave
	ret 
