default rel
global main: function
extern printf                                           ; near

SECTION .text   align=1 exec                            ; section number 1, code
main:   ; Function begin
        push    rbp                                     ; 0000 _ 55
        mov     rbp, rsp                                ; 0001 _ 48: 89. E5
        sub     rsp, 16                                 ; 0004 _ 48: 83. EC, 10
        
        mov     dword [rbp-5H], 0A6F6177h               ; 0008 _ C7. 45, FB, 0A6F6177
        mov     byte [rbp-1H], 0                        ; 000F _ C6. 45, FF, 00
        
        mov     byte [rbp-5H], 6Dh                      ; 0013 _ C6. 45, FB, 6D
        
        lea     rdi, [rbp-5H]                           ; 0017 _ 48: 8D. 45, FB
        ;mov     rdi, rax                                ; 001B _ 48: 89. C7
        mov     eax, 0                                  ; 001E _ B8, 00000000
        call    printf                                  ; 0023 _ E8, 00000000(PLT r)
        
        mov     eax, 69                                 ; 0028 _ B8, 00000045
        leave                                           ; 002D _ C9
        ret                                             ; 002E _ C3
; main End of function


