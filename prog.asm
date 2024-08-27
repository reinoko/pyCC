; Disassembly of file: prog.o
; Mon Aug 26 16:42:13 2024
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
        sub     rsp, 16                                 ; 0004 _ 48: 83. EC, 10
        mov     dword [rbp-4H], 1                       ; 0008 _ C7. 45, FC, 00000001
        mov     dword [rbp-8H], 2124069                 ; 000F _ C7. 45, F8, 00206925
        mov     edx, dword [rbp-4H]                     ; 0016 _ 8B. 55, FC
        lea     rax, [rbp-8H]                           ; 0019 _ 48: 8D. 45, F8
        mov     esi, edx                                ; 001D _ 89. D6
        mov     rdi, rax                                ; 001F _ 48: 89. C7
        mov     eax, 0                                  ; 0022 _ B8, 00000000
        call    printf                                  ; 0027 _ E8, 00000000(PLT r)
        mov     eax, 0                                  ; 002C _ B8, 00000000
        leave                                           ; 0031 _ C9
        ret                                             ; 0032 _ C3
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
        dd 00000033H, 100E4100H                         ; 0024 _ 51 269369600 
        dd 0D430286H, 070C6E06H                         ; 002C _ 222495366 118255110 
        dd 00000008H                                    ; 0034 _ 8 


