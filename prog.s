default rel
global main: function

SECTION .text   align=1 exec
extern printf
main:
        push	rbp
        mov	rbp, rsp
        sub     rsp, 64
        mov     dword [rbp-0H], 25
        mov     dword [rbp-4H], 69
        mov     dword [rbp-8H], 6f6177H
        mov     byte [rbp-3H], 0
                
        mov     eax, dword [rbp-0H]
        cmp     eax, dword [rbp-4H]
        jge     ?_001
        mov     dword [rbp-13H], 60
                
        mov     eax, dword [rbp-4H]
        cmp     eax, dword [rbp-13H]
        jge     ?_002
        lea     rdi, [rbp-8H]
        mov     eax, 0
        call    printf
?_002:
                
        mov     eax, dword [rbp-0H]
        cmp     eax, dword [rbp-13H]
        jge     ?_003
        mov     byte [rbp-8H], 'm'
        lea     rdi, [rbp-8H]
        mov     eax, 0
        call    printf
?_003:
        lea     rdi, [rbp-8H]
        mov     eax, 0
        call    printf
        mov     byte [rbp-8H], 'h'
?_001:
        lea     rdi, [rbp-8H]
        mov     eax, 0
        call    printf
        mov     eax, 69
	leave
	ret 
