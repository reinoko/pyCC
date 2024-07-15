	.file	"prog.c"
	.text
	.globl	main
	.type	main, @function
main:
.LFB0:
	pushq	%rbp
	movq	%rsp, %rbp
	movl	$32, -12(%rbp)
	movl	$69, -8(%rbp)
	movl	$0, -4(%rbp)
	movl	-12(%rbp), %eax
	cmpl	-8(%rbp), %eax
	jge	.L2
	movl	$1, -4(%rbp)
.L2:
	movl	$3, %eax
	popq	%rbp
	ret

