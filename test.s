	.section	__TEXT,__text,regular,pure_instructions
	.globl	_if_else
	.align	4, 0x90
_if_else:
	pushl	%ebp
	movl	%esp, %ebp
	subl	$12, %esp
	movl	8(%ebp), %eax
	movl	%eax, -4(%ebp)
	movl	-4(%ebp), %eax
	cmpl	$0, %eax
	jle	LBB1_2
	movl	$1, -12(%ebp)
	jmp	LBB1_3
LBB1_2:
	movl	$0, -12(%ebp)
LBB1_3:
	movl	-12(%ebp), %eax
	movl	%eax, -8(%ebp)
	movl	-8(%ebp), %eax
	addl	$12, %esp
	popl	%ebp
	ret


.subsections_via_symbols

