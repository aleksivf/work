	.file	"main.c"
	.intel_syntax noprefix
# GNU C23 (GCC) version 16.2.1 20260810 (x86_64-pc-linux-gnu)
#	compiled by GNU C version 16.2.1 20260810, GMP version 6.3.0, MPFR version 4.2.2, MPC version 1.4.1, isl version isl-0.28-GMP

# GGC heuristics: --param ggc-min-expand=100 --param ggc-min-heapsize=131072
# options passed: -masm=intel -mtune=generic -march=x86-64
	.text
	.section	.rodata
.LC0:
	.string	"fuck system"
	.text
	.globl	"main"
	.type	"main", @function
"main":
.LFB0:
	.cfi_startproc
	push	rbp	#
	.cfi_def_cfa_offset 16
	.cfi_offset 6, -16
	mov	rbp, rsp	#,
	.cfi_def_cfa_register 6
	sub	rsp, 16	#,
# main.c:6:     int c = a + b;
	mov	edx, DWORD PTR -12[rbp]	# tmp104, a
	mov	eax, DWORD PTR -8[rbp]	# tmp105, b
	add	eax, edx	# c_3, tmp104
	mov	DWORD PTR -4[rbp], eax	# c, c_3
# main.c:8:     puts("fuck system");
	lea	rax, .LC0[rip]	# tmp106,
	mov	rdi, rax	#, tmp106
	call	"puts"@PLT	#
	mov	eax, 0	# _6,
# main.c:9: }
	leave	
	.cfi_def_cfa 7, 8
	ret	
	.cfi_endproc
.LFE0:
	.size	"main", .-"main"
	.ident	"GCC: (GNU) 16.2.1 20260810"
	.section	.note.GNU-stack,"",@progbits
