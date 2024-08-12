; Disassembly of file: prog.o
; Sun Aug 11 15:35:25 2024
; Mode: 64 bits
; Syntax: YASM/NASM
; Instruction set: 8086, x64

default rel

global main: function

extern printf                                           ; near


SECTION .text   align=1 exec                         ; section number 1, code

main:   ; Function begin
        ;endbr64                                         ; 0000 _ F3: 0F 1E. FA
        push    rbp                                     ; 0004 _ 55
        mov     rbp, rsp                                ; 0005 _ 48: 89. E5
        sub     rsp, 64                                 ; 0008 _ 48: 83. EC, 10
        
        mov     dword [rbp-0H], 25                      ; 000C _ C7. 45, FC, 00000
        
        mov     dword [rbp-4H], 6F6177H               ; 0013 _ C7. 45, F7, 0A 6F 61 77
        mov     byte [rbp-1H], 0                        ; 001A _ C6. 45, FB, 00
        
        mov     byte [rbp-4H], 'm'                      ; 001E _ C6. 45, F7, 6D
        
        lea     rdi, [rbp-4H]                           ; 0022 _ 48: 8D. 45, F7
        mov     eax, 0                                  ; 0029 _ B8, 00000000
        call    printf                                  ; 002E _ E8, 00000000(PLT r)
        
        mov     eax, 69                                 ; 0033 _ B8, 00000045
        leave
	ret
; main End of function

