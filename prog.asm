; Disassembly of file: prog.o
; Fri Aug  2 12:24:12 2024
; Type: ELF64
; Syntax: NASM
; Instruction set: 8086, x64

default rel

global main: function


SECTION .text   align=1 exec                            ; section number 1, code

main:   ; Function begin
        push    rbp                                     ; 0000 _ 55
        mov     rbp, rsp                                ; 0001 _ 48: 89. E5
        mov     dword [rbp-8H], 32                      ; 0004 _ C7. 45, F8, 00000020
        mov     dword [rbp-0CH], 69                     ; 000B _ C7. 45, F4, 00000045
        mov     dword [rbp-4H], 0                       ; 0012 _ C7. 45, FC, 00000000
        mov     eax, dword [rbp-8H]                     ; 0019 _ 8B. 45, F8
        cmp     eax, dword [rbp-0CH]                    ; 001C _ 3B. 45, F4
        jge     ?_001                                   ; 001F _ 7D, 07
        mov     dword [rbp-4H], 1                       ; 0021 _ C7. 45, FC, 00000001
?_001:  mov     eax, dword [rbp-4H]                     ; 0028 _ 8B. 45, FC
        pop     rbp                                     ; 002B _ 5D
        ret                                             ; 002C _ C3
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
        dd 0000002DH, 100E4100H                         ; 0024 _ 45 269369600 
        dd 0D430286H, 070C6806H                         ; 002C _ 222495366 118253574 
        dd 00000008H                                    ; 0034 _ 8 


