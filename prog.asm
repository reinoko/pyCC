; Disassembly of file: prog.o
; Mon Aug 26 18:51:54 2024
; Type: ELF64
; Syntax: NASM
; Instruction set: 8086, x64

default rel

global main: function

extern printf                                           ; near


SECTION .text   align=1 exec                            ; section number 1, code

main:   ; Function begin
        push    rbp                                     ; 0000 _ 55
        mov     rbp, rsp                                ; 0001 _ 48: 89. E5
        sub     rsp, 32                                 ; 0004 _ 48: 83. EC, 20
        mov     dword [rbp-4H], 1                       ; 0008 _ C7. 45, FC, 00000001
        mov     dword [rbp-8H], 0                       ; 000F _ C7. 45, F8, 00000000
        mov     dword [rbp-0CH], 2                      ; 0016 _ C7. 45, F4, 00000002
        mov     dword [rbp-10H], 2112073                ; 001D _ C7. 45, F0, 00203A49
        mov     dword [rbp-14H], 2124069                ; 0024 _ C7. 45, EC, 00206925
        jmp     ?_003                                   ; 002B _ EB, 3A

?_001:  lea     rax, [rbp-10H]                          ; 002D _ 48: 8D. 45, F0
        mov     rdi, rax                                ; 0031 _ 48: 89. C7
        mov     eax, 0                                  ; 0034 _ B8, 00000000
        call    printf                                  ; 0039 _ E8, 00000000(PLT r)
        mov     edx, dword [rbp-8H]                     ; 003E _ 8B. 55, F8
        lea     rax, [rbp-14H]                          ; 0041 _ 48: 8D. 45, EC
        mov     esi, edx                                ; 0045 _ 89. D6
        mov     rdi, rax                                ; 0047 _ 48: 89. C7
        mov     eax, 0                                  ; 004A _ B8, 00000000
        call    printf                                  ; 004F _ E8, 00000000(PLT r)
        mov     eax, dword [rbp-0CH]                    ; 0054 _ 8B. 45, F4
        cmp     eax, dword [rbp-8H]                     ; 0057 _ 3B. 45, F8
        jge     ?_002                                   ; 005A _ 7D, 07
        mov     dword [rbp-4H], 0                       ; 005C _ C7. 45, FC, 00000000
?_002:  add     dword [rbp-8H], 1                       ; 0063 _ 83. 45, F8, 01
?_003:  cmp     dword [rbp-4H], 0                       ; 0067 _ 83. 7D, FC, 00
        jnz     ?_001                                   ; 006B _ 75, C0
        mov     eax, 0                                  ; 006D _ B8, 00000000
        leave                                           ; 0072 _ C9
        ret                                             ; 0073 _ C3
; main End of function


SECTION .data   align=1 noexec                          ; section number 2, data


SECTION .bss    align=1 noexec                          ; section number 3, bss


SECTION .note.gnu.property align=8 noexec               ; section number 4, const

        db 04H, 00H, 00H, 00H, 20H, 00H, 00H, 00H       ; 0000 _ .... ...
        db 05H, 00H, 00H, 00H, 47H, 4EH, 55H, 00H       ; 0008 _ ....GNU.
        db 02H, 00H, 01H, 0C0H, 04H, 00H, 00H, 00H      ; 0010 _ ........
        db 00H, 00H, 00H, 00H, 00H, 00H, 00H, 00H       ; 0018 _ ........
        db 01H, 00H, 01H, 0C0H, 04H, 00H, 00H, 00H      ; 0020 _ ........
        db 01H, 00H, 00H, 00H, 00H, 00H, 00H, 00H       ; 0028 _ ........


SECTION .eh_frame align=8 noexec                        ; section number 5, const

        db 14H, 00H, 00H, 00H, 00H, 00H, 00H, 00H       ; 0000 _ ........
        db 01H, 7AH, 52H, 00H, 01H, 78H, 10H, 01H       ; 0008 _ .zR..x..
        db 1BH, 0CH, 07H, 08H, 90H, 01H, 00H, 00H       ; 0010 _ ........
        db 1CH, 00H, 00H, 00H, 1CH, 00H, 00H, 00H       ; 0018 _ ........
        dd main-$-20H                                   ; 0020 _ 00000000 (rel)
        dd 00000074H, 100E4100H                         ; 0024 _ 116 269369600 
        dd 0D430286H, 0C6F0206H                         ; 002C _ 222495366 208601606 
        dd 00000807H                                    ; 0034 _ 2055 


